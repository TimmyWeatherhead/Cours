---
id: Timmy-IND-ATE-AMDE-001
titre: Des fonctions techniques à l'AMDEC
niveau: avance
classe: BAC+3
tags: [but-gmp, analyse-fonctionnelle, amdec, criticite, fiabilite]
ordre: 5
resume: Dans le contexte de conception de la cellule d'AeroRive, chaque fonction technique peut se perdre, se dégrader ou se produire hors commande. L'AMDEC relie modes, causes, effets et détection, hiérarchise les actions et publie des risques et une configuration révisée vers l'intégration.
---

> **Fil rouge 2 (analyse fonctionnelle technique)** · **Référentiel : normes françaises (NF) reprenant des normes européennes (EN), NF EN IEC 60812 (édition d'octobre 2018), reprise d'une norme de la Commission électrotechnique internationale (IEC)** · **Vient de** : [Le diagramme de blocs : flux et interfaces](diagramme-de-blocs.md) · **Sert à** : [AMDEC (analyse des modes de défaillance, de leurs effets et de leur criticité) procédé de fabrication](amdec-processus-fabrication.md), [AMDEC moyen neuf, chantier et réception](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md), [Risques](../../management-de-projet/fil-4-pilotage/risques.md), [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md), [Cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Développer », niveau 2 « Proposer des solutions dans un cas complexe » et niveau 3 « Proposer des solutions validées », composante essentielle « En validant chaque solution de façon pertinente » ; ressources R3.05, R4.05 et R5.05 « Ingénierie de construction mécanique » ; approfondissement : Diplôme d'ingénieur du Conservatoire national des arts et métiers (Cnam), spécialité mécanique, parcours structure (CYC9403A), inscrit au répertoire national des certifications professionnelles (RNCP) sous les fiches 39056 puis 42534, blocs de compétences BC02 (bloc « Concevoir, dimensionner et protyper [sic] des produits ou des systèmes mécaniques industriels complexes ») et BC04 (bloc « Installer, mettre en service, maintenir et faire évoluer techniquement les systèmes mécaniques industriels complexes ») ; référentiel du métier : NF EN IEC 60812

**À la fin de ce cours, vous saurez :**

- trouver les trois façons dont une fonction peut échouer (exercices 1 et 2) ;
- écrire une ligne d'analyse sans mélanger cause et effet (exercice 3) ;
- juger si un contrôle voit vraiment la panne à temps (exercice 4) ;
- choisir les actions à payer avec un budget limité (exercice 5) ;
- calculer une disponibilité et un délai entre deux essais (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème : une cellule qui marche, jusqu'au premier carton qui tombe

Le diagramme de blocs du cours précédent montre comment la cellule de palettisation remplit ses fonctions. Le convoyeur amène les cartons, le robot les prend par ventouses, l'automate programmable (API) compte les couches. Tout cela décrit la cellule quand elle marche.

Or une cellule tombe aussi en panne. Un vacuostat encrassé par la poussière fine d'emballage ne voit plus la perte de vide : le carton de 12 kg tombe pendant le transfert. Un opérateur neutralise (« shunte ») la barrière immatérielle pour évacuer une palette plus vite : la protection des personnes disparaît.

L'**analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC)** recense ces défaillances avant qu'elles n'arrivent. Elle part des fonctions techniques, pas des pannes déjà vues. Elle classe chaque défaillance par sa criticité, puis décide des actions qui la font baisser.

L'AMDEC sert à valider une conception. Elle montre que la solution choisie reste sûre et disponible quand une ventouse s'use ou qu'un capteur s'encrasse.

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
- **Cause.** Ce qui produit le mode : lèvres de ventouse usées, vérin grippé par les poussières d'emballage, câble coupé.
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

Le fil 2 a fourni les entrées. Les fonctions techniques (FT), comme FT22 (maintenir le carton), viennent du [diagramme FAST](diagramme-fast.md) (technique d'analyse fonctionnelle et systématique). Le diagramme de blocs fournit les constituants. Leurs flux et leurs interfaces y figurent aussi : électricité, air comprimé, signaux. Les effets se lisent sur les [fonctions de service](../fil-1-analyse-besoin/fonctions-de-service.md) du fil 1.

L'AMDEC range ces informations dans une **grille** : un tableau dont chaque ligne est un mode de défaillance. Les colonnes suivent la chaîne : fonction technique, constituant, mode, cause, effet, détection, puis trois notes et la criticité. Une colonne d'actions et une colonne de nouvelle criticité ferment la ligne.

La grille parcourt le diagramme de blocs, bloc par bloc, flux par flux. Un bloc oublié dans le diagramme sera aussi oublié dans la grille.

::: facile
On part du **diagramme de blocs** de la cellule.
On prend chaque partie, l'une après l'autre.
Pour chaque partie, on écrit ses pannes dans un **tableau**.
Chaque ligne du tableau décrit une seule panne.
:::

## Trois analyses à ne pas confondre

La même méthode s'applique à trois objets. On écrit lequel en tête de la grille, car les mots « fonction » et « cause » changent de sens.

| Analyse | Objet étudié | Chez AeroRive |
|---|---|---|
| AMDEC **produit** (ce cours) | la chose que l'on conçoit | la cellule, conçue par Mécapont : le préhenseur tient-il le carton ? |
| AMDEC **procédé** ([cours suivant](amdec-processus-fabrication.md)) | les opérations qui fabriquent une pièce | le perçage d'un support : le trou est-il au bon endroit ? |
| AMDEC **moyen** ([fil 3](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md)) | une machine installée chez celui qui l'utilise | la cellule sur la ligne 3 : arrête-t-elle la production ? |

**Attention.** Aucune des trois ne déclare une machine conforme. Le fabricant doit suivre une procédure à part, avec son analyse des risques, son dossier et le marquage CE. À partir du 20 janvier 2027, elle est fixée par le [règlement (UE) 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/oj).

::: facile
On peut étudier un **produit**, une **façon de fabriquer** ou une **machine**.
On choisit avant de commencer.
Ce cours étudie la cellule comme un produit.
L'analyse ne donne pas le marquage de conformité.
:::

## Quand cette analyse aide, quand elle gêne

| Situation | L'AMDEC… | Quoi faire |
|---|---|---|
| La machine est encore sur les plans | **aide** : corriger coûte une heure de dessin | la mener avant la commande des pièces |
| Plusieurs métiers connaissent chacun un bout | **aide** : la grille réunit ce qu'ils savent | inviter la maintenance et la sécurité |
| Deux pannes arrivent ensemble | **gêne** : une ligne ne montre qu'une panne à la fois | compléter par un arbre des défaillances |
| On remplit la grille pour le client, la veille de la réception | **gêne** : plus rien ne peut changer | garder l'analyse courte, mais la faire tôt |

::: facile
On cherche les pannes **avant** de construire.
Corriger un dessin coûte peu.
Corriger une machine coûte cher.
:::

# Les règles et les outils

## Règle 1 : poser trois questions à chaque fonction

Cette règle évite d'oublier les pannes que personne n'a encore vues. On prend chaque fonction technique, l'une après l'autre, et l'on pose trois questions. Que se passe-t-il si la fonction ne se fait plus ? Si elle se fait mal ? Si elle se fait sans être commandée ?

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

## Règle 2 : écrire la ligne, de la cause à l'effet

Cette règle évite les lignes que l'on ne comprend plus trois mois après.

Une ligne de la grille se lit comme une phrase : « cette cause produit ce mode, qui a cet effet sur cette fonction de service ; on le voit par ce moyen. » L'effet s'écrit jusqu'au [cahier des charges](../fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md), avec le nom de la fonction de service touchée.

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

## Règle 3 : donner trois notes et les multiplier

Cette règle évite de discuter deux heures de la panne la plus bruyante.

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

Les classes de fréquence ne se chevauchent pas : chaque borne appartient à une seule classe. Un mode qui survient 4 fois par an relève de $F = 3$ ; un mode qui survient une fois par semaine aussi.

La criticité va de $1 \times 1 \times 1 = 1$ à $4 \times 4 \times 4 = 64$. Les grilles se fixent avant la première cotation. Ensuite, le groupe de travail ne les change plus.

**Ce que cela représente.**

- **Données.** Le mode « le vacuostat ne détecte pas une perte de vide » : carton lâché, palette à refaire ($G = 3$), membrane encrassée une à trois fois par an ($F = 2$), rien ne surveille le vacuostat ($D = 4$).
- **Méthode.** On multiplie les trois notes : $C = G \times F \times D = 3 \times 2 \times 4$.
- **Résultat.** $C = 24$ sur un maximum de 64.
- **Interprétation.** La note de détection pèse autant que la gravité : un capteur de surveillance qui tombe en panne sans bruit est un mode critique.

## Règle 4 : agir, puis recalculer

Cette règle évite une belle grille qui ne change rien à la machine. Le groupe de travail fixe un **seuil d'action** avant la cotation. Le cours retient deux règles :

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

## Règle 5 : relier les pannes au temps

Cette règle évite de noter une fréquence au hasard quand le fournisseur a des chiffres.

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

## Approfondissement : ce que l'indice ne dit pas (BAC+5)

**Des rangs, pas des mesures.** Une note de 4 ne vaut pas deux fois une note de 2. Le produit mélange donc des situations très différentes. Les notes $(4\,;\,1\,;\,4)$ et $(1\,;\,4\,;\,4)$ donnent toutes les deux 16. La première est une blessure rare et invisible, la seconde un arrêt bénin et fréquent.

C'est la raison de la règle de gravité : $G = 4$ déclenche une action, quel que soit le produit. L'édition 2018 de la norme NF EN IEC 60812 présente plusieurs façons de classer les modes, dont cet indice.

**De la note de fréquence au calcul.** On note $T$ la durée de production d'une année, soit 3 080 h. Un mode de taux constant $\lambda$ survient en moyenne $\lambda T$ fois par an :

- $\lambda T < 1$ : c'est la note $F = 1$ ;
- $1 \leq \lambda T < 4$ : c'est la note $F = 2$.

Pour la chaîne de préhension, $\lambda T = 2 \times 10^{-4} \times 3\,080 = 0{,}616$. Ses pannes franches ont donc la note 1. La probabilité d'en voir au moins une dans l'année est celle de l'[événement contraire](../../mathematiques/fil-4-statistiques/probabilites-simples.md) : $1 - e^{-0{,}616} \approx 0{,}46$.

**L'usure échappe à ce calcul.** Une ventouse neuve ne s'use pas comme une ventouse de trois mois. Son taux augmente avec l'âge. On la remplace donc à date fixe.

## Tableau des symboles et des termes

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

Ce cours ferme le fil 2. Le fil 1 avait fixé les fonctions de service et leurs critères, dont la disponibilité d'au moins 95 %. Les cours du fil 2 ont décrit comment la solution choisie les remplit : [fonctions techniques](diagramme-fast.md), [activités](sadt-idef0.md), puis [blocs et flux](diagramme-de-blocs.md). L'AMDEC reprend ces blocs et demande ce qui se passe quand l'un d'eux faiblit.

Ses résultats partent dans trois directions. Les lignes encore au-dessus du seuil entrent au registre des [risques](../../management-de-projet/fil-4-pilotage/risques.md) du projet. Les taux de défaillance se calculent avec le cours [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md). Les actions décidées deviennent des essais de la branche droite du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md).

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours reste dans le [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) **Conception de la cellule**. Il reçoit les événements `CdCF approuvé`, `Offre retenue` et `Baseline d'interfaces`. Il transmet `Configuration de référence publiée`, avec les risques et les essais à prévoir.

Si l'on change une pièce ou un programme, on crée une nouvelle révision, et l'on relit les lignes touchées.

# Exemple travaillé

Le bureau d'études de l'intégrateur ouvre la grille AMDEC du préhenseur. Autour de la table : la conception, la maintenance d'AeroRive et le responsable de la sécurité. Le seuil d'action est fixé à $C \geq 12$, avec la règle de gravité.

**Étape 1, choisir la fonction.** Le diagramme de blocs place le préhenseur entre le robot et le carton. Sa fonction technique FT22 est « maintenir le carton » pendant le transfert. Les ventouses, le générateur de vide, le distributeur et le vacuostat la réalisent.

**Étape 2, chercher les trois modes.** La règle 1 donne la perte (plus de vide), la dégradation (vide insuffisant) et la fonction intempestive (lâcher du carton hors dépose).

**Étape 3, remplir les lignes.** Pour chaque mode, on écrit la cause, l'effet sur une fonction de service et la détection, puis on cote avec les grilles de la règle 3.

| Mode | Cause | Effet | Détection | $G$ | $F$ | $D$ | $C$ |
|---|---|---|---|---|---|---|---|
| perte : plus de vide | coupure de l'air 6 bar (FC10) | aucune prise, arrêt court (FP1) | le vacuostat arrête le robot avant le transfert | 2 | 2 | 1 | 4 |
| dégradation : vide insuffisant | lèvres de ventouse usées | carton qui glisse, prise ratée (FP1) | contrôle visuel à la prise de poste | 2 | 4 | 2 | 16 |
| intempestive : lâcher hors dépose | câble de commande du distributeur coupé | carton tombé, palette à refaire (FP1) | aucune avant la chute | 3 | 1 | 4 | 12 |

**Étape 4, calculer et comparer au seuil.** Les trois criticités valent :

$$C_1 = 2 \times 2 \times 1 = 4$$

$$C_2 = 2 \times 4 \times 2 = 16$$

$$C_3 = 3 \times 1 \times 4 = 12$$

**Ce que cela représente.**

- **Données.** Les trois lignes du tableau, le seuil $C \geq 12$ et la règle de gravité ; aucune ligne n'a $G = 4$.
- **Méthode.** On compare chaque criticité au seuil : $C_1 = 4 < 12$, $C_2 = 16 \geq 12$, $C_3 = 12 \geq 12$.
- **Résultat.** Deux lignes demandent une action, dans l'ordre $C_2 = 16 > C_3 = 12$ : la dégradation, puis la fonction intempestive.
- **Interprétation.** La perte de vide est la plus visible, mais la moins critique : le vacuostat l'arrête avant l'effet.

**Étape 5, choisir les actions et recoter.** Pour la dégradation, on remplace les ventouses toutes les 4 semaines. La cause ne survient plus qu'une à trois fois par an : $F$ passe de 4 à 2.

Pour la fonction intempestive, on monte un distributeur bistable, qui garde le vide si son signal disparaît. Le carton reste tenu ; l'effet devient un arrêt court à la dépose suivante, et $G$ passe de 3 à 1.

$$C_2' = 2 \times 2 \times 2 = 8$$

$$C_3' = 1 \times 1 \times 4 = 4$$

**Ce que cela représente.**

- **Données.** Les criticités avant action, $C_2 = 16$ et $C_3 = 12$, et les notes modifiées par les actions.
- **Méthode.** On recalcule avec les nouvelles notes : $C_2' = 2 \times 2 \times 2 = 8$ et $C_3' = 1 \times 1 \times 4 = 4$.
- **Résultat.** $C_2' = 8 < 12$ et $C_3' = 4 < 12$ : les deux lignes sont fermées.
- **Interprétation.** Une action de maintenance a réduit $F$, une action de conception a réduit $G$. La détection de la ligne 3 reste mauvaise, mais son effet est devenu bénin.

**Étape 6, vérifier la fiabilité.** La règle 5 donne, pour la chaîne de préhension, $\lambda = 2 \times 10^{-4}$ par heure, une MTBF de 5 000 h et $R(140) \approx 0{,}972$ sur l'essai de réception.

Ce programme refait les calculs. Remplacez les notes et les taux par les vôtres :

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
print(f"Taux de la chaîne : {rate * 10_000:.0f} pannes pour 10 000 h")
print(f"MTBF : {mtbf:.0f} h")
print(f"R({TEST_HOURS} h) = {reliability:.3f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : partir des pannes déjà vues.
>
> **Copie fautive.** Le groupe liste les pannes de l'ancien poste manuel, puis s'arrête.
>
> **Diagnostic.** L'ancien poste n'avait pas de vacuostat. La panne « vacuostat aveugle » ne sera jamais écrite.
>
> **Correction.** On part des fonctions techniques, et l'on pose trois questions à chacune.

> **Piège n°2** : regarder seulement le produit $C$.
>
> **Copie fautive.** « L'arrêt d'urgence peut rester collé : $4 \times 1 \times 2 = 8$. Sous le seuil, on passe. »
>
> **Diagnostic.** Une personne est exposée. Une fréquence de 1 ne veut pas dire jamais.
>
> **Correction.** On lit la colonne $G$ d'abord : $G = 4$ demande toujours une action.

> **Piège n°3** : appeler « détection » ce qui arrive après.
>
> **Copie fautive.** « Le capteur de sortie voit qu'un carton manque : $D = 1$. »
>
> **Diagnostic.** Le carton est déjà par terre. Le capteur constate, il ne protège pas.
>
> **Correction.** Le moyen agit-il **avant** l'effet ? Sinon, $D = 4$.

> **Piège n°4** : baisser la gravité parce que l'on a mieux surveillé.
>
> **Copie fautive.** Après l'ajout d'un capteur, $G$ passe de 3 à 2.
>
> **Diagnostic.** Si le capteur rate, la palette tombe toujours. L'effet n'a pas changé.
>
> **Correction.** Un contrôle change $D$. Seule une modification de la machine change $G$.

> **Piège n°5** : fermer la ligne dès que l'action est commandée.
>
> **Copie fautive.** « Le nouveau distributeur est acheté : $C' = 4$, ligne fermée. »
>
> **Diagnostic.** Est-il monté ? A-t-on coupé son câble pour voir si le carton tient ?
>
> **Correction.** On recalcule après l'essai, pas après la facture.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les pannes d'un frein de vélo

**Difficulté : 1/5**

La fonction du frein est « ralentir le vélo ». Voici cinq pannes :

- **a.** le câble casse, plus rien ne se passe ;
- **b.** les patins sont usés, il faut deux fois plus de distance ;
- **c.** le câble reste coincé, le frein serre tout seul ;
- **d.** la jante est mouillée, le freinage est faible ;
- **e.** un patin est tombé, le frein avant ne freine plus du tout.

1. Ranger chaque panne : perte, dégradation ou fonction intempestive.
2. Quelle famille oublie-t-on le plus souvent ?

**Solution**

1. Perte : a et e. Dégradation : b et d. Fonction intempestive : c.

2. La **fonction intempestive**. On pense au frein qui ne marche pas, rarement au frein qui marche quand on ne veut pas. C'est pourtant ce qui fait tomber dans une descente.

## Exercice 2 — La butée du convoyeur

**Difficulté : 2/5**

Une butée arrête chaque carton en position de prise. Le groupe a noté trois modes :

| Mode | Cause | $G$ | $F$ | $D$ |
|---|---|---|---|---|
| la butée ne monte pas | vérin grippé | 2 | 3 | 1 |
| elle monte trop tard, le carton est décalé | air trop faible | 2 | 3 | 3 |
| elle monte sous un carton qui passe | capteur encrassé | 2 | 2 | 4 |

1. Donner la famille de chaque mode.
2. Calculer les criticités.
3. Avec un seuil de 12, que traite-t-on, et dans quel ordre ?

**Solution**

1. Perte, dégradation, fonction intempestive.

2. $2 \times 3 \times 1 = 6$, $2 \times 3 \times 3 = 18$ et $2 \times 2 \times 4 = 16$.

3. La butée en retard (18), puis la butée qui monte au mauvais moment (16). La première ligne reste à 6.

**À retenir.** La panne la plus visible, la butée bloquée, est la moins critique : l'automate la voit tout de suite.

## Exercice 3 — Réparer trois lignes mal écrites

**Difficulté : 2/5**

| | Mode | Cause | Effet |
|---|---|---|---|
| **a** | l'opérateur a mal réglé | le carton tombe | arrêt |
| **b** | le moteur du convoyeur chauffe et le capteur est sale | poussière | cartons bloqués |
| **c** | vide insuffisant | vide insuffisant | problème |

1. Dire ce qui ne va pas dans chaque ligne.
2. Récrire la ligne **a**. On sait que la pression était réglée à 4 bar au lieu de 6.

**Solution**

1. Les défauts :

- **a.** La cause est à la place du mode, et l'effet à la place de la cause.
- **b.** Deux modes dans une ligne : il en faut deux, avec des causes et des notes différentes.
- **c.** La cause répète le mode, et « problème » ne cite aucune fonction de service.

2. Mode : vide insuffisant. Cause : pression réglée à 4 bar, sans repère sur le cadran. Effet : carton lâché, palette à refaire, FP1 touchée.

**À retenir.** « L'opérateur a mal fait » n'est jamais une cause complète. On cherche ce qui a rendu l'erreur possible : ici, un cadran sans repère.

## Exercice 4 — Le contrôle est-il vraiment bon ?

**Difficulté : 3/5**

Pour la ligne « le carton glisse », l'automate arrête maintenant le robot si le vide est trop faible avant la levée. Le fournisseur fait un essai avec un carton neuf, et annonce $D = 1$ au lieu de 3. La ligne avait $G = 3$ et $F = 2$.

1. Calculer la criticité avant et après.
2. Que prouve l'essai du fournisseur ?
3. Proposer trois essais qui cherchent vraiment à mettre le contrôle en défaut.
4. Quelle note garder en attendant ?

**Solution**

1. $3 \times 2 \times 3 = 18$, puis $3 \times 2 \times 1 = 6$.

2. Que le robot part quand tout va bien. Il ne prouve pas que le robot **s'arrête** quand le vide manque.

3. Un carton troué, une ventouse déchirée, un câble de vacuostat débranché. À chaque fois, le robot doit rester à l'arrêt.

4. $D = 3$, donc 18. La ligne reste ouverte jusqu'aux trois essais.

## Exercice 5 — Cinq modes, 6 000 €

**Difficulté : 4/5**

Avant la réception, cinq modes restent à décider. Le plan les situe.

![Plan de la cellule robotisée, vue de dessus, sans échelle : convoyeur d'accumulation avec butée (M4), robot à 4 axes au centre avec son préhenseur à ventouses (M2) et son vacuostat (M1), générateur de vide et silencieux (M5), barrières immatérielles aux sorties de palettes (M3), magasin de palettes vides, table de sortie vers la filmeuse, enceinte grillagée et portillon de maintenance](img/amdec-cellule.svg)

| Mode | Effet | $G$ | $F$ | $D$ |
|---|---|---|---|---|
| M1 : vacuostat encrassé, il ne voit plus rien | carton lâché, palette à refaire | 3 | 2 | 4 |
| M2 : ventouses usées | prise ratée, arrêt court | 2 | 4 | 2 |
| M3 : barrière neutralisée pour aller plus vite | une personne entre près du robot | 4 | 2 | 3 |
| M4 : butée bloquée en bas | arrêt du convoyeur | 2 | 3 | 1 |
| M5 : silencieux du générateur bouché | prises ratées | 2 | 3 | 3 |

| Action | Mode | Coût | Effet sur les notes |
|---|---|---|---|
| A1 : l'automate vérifie le vacuostat à chaque cycle | M1 | 1 800 € | $D$ : 4 → 1 |
| A2 : ventouses changées toutes les 4 semaines | M2 | 900 € | $F$ : 4 → 2 |
| A3 : barrière qui laisse passer la palette, pas la personne | M3 | 3 500 € | $F$ : 2 → 1 ; $D$ : 3 → 1 |
| A4 : filtre et silencieux plus gros | M5 | 600 € | $F$ : 3 → 1 |

1. Calculer les criticités et classer les modes.
2. Quelles actions payer ?
3. Vérifier qu'aucune autre combinaison ne fait mieux.
4. Quelle ligne reste ouverte ? Qu'en fait-on ?

**Solution**

1. M1 : 24, M2 : 16, M3 : 24, M4 : 6, M5 : 18. M3 passe en tête, car sa gravité vaut 4.

2. A3, puis A1, puis A4 : $3\,500 + 1\,800 + 600 = 5\,900$ €. Avec A2, on arriverait à 6 800 €.

3. A3 est obligatoire. Il reste 2 500 € :

| Choix | Coût | Baisse de criticité |
|---|---|---|
| A1 et A4 | 2 400 € | $18 + 12 = 30$ |
| A2 et A4 | 1 500 € | $8 + 12 = 20$ |
| A1 et A2 | 2 700 € | trop cher |

4. **M2**, à 16. On l'inscrit au registre des [risques](../../management-de-projet/fil-4-pilotage/risques.md), avec A2 au budget suivant. En attendant, l'opérateur regarde les ventouses à chaque prise de poste.

![Criticité des 5 modes de la cellule avant actions (barres orange : 24, 16, 24, 6, 18) et après les actions retenues dans le budget de 6 000 € (barres vertes : 6, 16, 4, 6, 6), avec le seuil d'action C = 12 (droite rouge) ; seul M2 reste au-dessus du seuil](img/amdec-criticite.svg)

**Sur le graphe.**

- **Barres orange, puis vertes.** Avant et après les actions payées.
- **Droite rouge.** Le seuil de 12.
- **Interprétation.** Une seule barre verte dépasse : c'est la ligne à suivre.

## Exercice 6 — Comparer deux fournisseurs

**Difficulté : 4/5**

Le cahier des charges demande une disponibilité d'au moins 95 %. La cellule produit 3 080 h par an.

| | Temps moyen entre deux pannes | Temps moyen de réparation |
|---|---|---|
| Mécapont | 50 h | 2 h |
| Second fournisseur | 45 h | 2,5 h |

1. Calculer la disponibilité de chaque cellule.
2. Exprimer, en symboles, le temps de réparation maximal pour une disponibilité minimale $A_{\min}$.
3. Le calculer pour le second fournisseur.
4. Comment pourrait-il gagner ces quelques minutes ?

**Solution**

1. $50/52 \approx 96{,}2$ % : accepté. $45/47{,}5 \approx 94{,}7$ % : refusé.

2. On note $M$ le temps entre pannes et $r$ le temps de réparation. On part de $\dfrac{M}{M + r} \geq A_{\min}$. Les nombres sont positifs, donc on peut multiplier et diviser sans changer le sens :

$$r \leq M \times \frac{1 - A_{\min}}{A_{\min}}$$

3. $45 \times \dfrac{0{,}05}{0{,}95} \approx 2{,}37$ h, soit environ 2 h 22 min. Il lui manque 8 min.

4. Une pièce de rechange rangée près de la cellule, un message clair sur le pupitre, une trappe sans outil. Réparer plus vite coûte souvent moins cher que tomber moins souvent en panne.

## Exercice 7 — Tester le vacuostat tous les combien ? (exercice pivot : exponentielle et probabilités)

**Difficulté : 5/5**

Un vacuostat encrassé ne prévient personne. Son taux de défaillance vaut $\lambda = 5 \times 10^{-4}$ par heure. On le teste toutes les $T$ heures, et l'on répare s'il le faut. La cellule tourne 14 h par jour.

1. Montrer que la probabilité qu'il soit aveugle juste avant l'essai vaut $p = 1 - e^{-\lambda T}$.
2. On accepte 5 % au plus. Exprimer $T$ en symboles, puis le calculer en jours de production.
3. On monte deux vacuostats indépendants, testés en même temps. Quelle est la probabilité que les deux soient aveugles ?
4. Quel délai peut-on alors accepter ?
5. La poussière de carton encrasse les deux appareils à la fois. Que vaut encore le calcul ?
6. Que choisir : un essai fréquent, deux vacuostats, ou l'action A1 de l'exercice 5 ?

**Rappel.** [Exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) : $\ln$ défait l'exponentielle. [Probabilités](../../mathematiques/fil-4-statistiques/probabilites-simples.md) : pour deux événements indépendants, on multiplie.

**Solution**

1. La probabilité de marcher encore après $T$ heures est $R(T) = e^{-\lambda T}$. Être aveugle est l'événement contraire : $p = 1 - e^{-\lambda T}$.

2. On veut $1 - e^{-\lambda T} \leq p_{\max}$, donc $e^{-\lambda T} \geq 1 - p_{\max}$. On prend le logarithme, puis on divise par $-\lambda$, ce qui retourne l'inégalité :

$$T \leq \frac{-\ln(1 - p_{\max})}{\lambda} \approx \frac{0{,}0513}{5 \times 10^{-4}} \approx 103 \text{ h}$$

   Cela fait environ 7 jours de production.

3. $p \times p = \left(1 - e^{-\lambda T}\right)^2$.

4. Il suffit que chacun ait $p \leq \sqrt{0{,}05} \approx 0{,}224$. La même formule donne $T \leq 506$ h, soit 36 jours.

5. Presque rien. Ils ne sont plus indépendants : quand l'un est encrassé, l'autre l'est sans doute aussi. On revient vers les 7 jours.

6. **L'action A1.** L'automate compare la mesure à ce qu'il attend, à chaque cycle : le délai entre deux essais passe de 7 jours à 3 secondes.

**Décision.** On garde un seul vacuostat, vérifié par l'automate à chaque cycle. Doubler une pièce n'aide que si les deux ne peuvent pas tomber pour la même raison.

Ce programme donne le délai entre deux essais. Remplacez le taux et la limite par les vôtres :

```python run
from math import log, sqrt

FAILURE_RATE = 5e-4
LIMIT = 0.05
HOURS_PER_DAY = 14

def test_interval(limit):
    """Durée maximale entre deux essais, en heures."""
    return -log(1 - limit) / FAILURE_RATE

for name, limit in (("un vacuostat", LIMIT), ("deux", sqrt(LIMIT))):
    hours = test_interval(limit)
    print(f"{name} : {hours:.0f} h, {hours / HOURS_PER_DAY:.0f} jours")
```

![Exercice 7 : probabilité que la surveillance soit aveugle selon le délai entre deux essais ; la limite de 5 % est atteinte à 103 h avec un vacuostat, à 506 h avec deux vacuostats indépendants](img/amdec-ex-essai.svg)

**Sur le graphe.**

- **Courbe orange.** Un seul vacuostat : la probabilité monte vite.
- **Courbe verte.** Deux vacuostats indépendants : elle reste basse plus longtemps.
- **Interprétation.** L'écart entre les courbes n'existe que si les deux appareils tombent pour des raisons différentes.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les trois façons dont une fonction peut échouer ?
2. « Ventouse usée » : est-ce un mode, une cause ou un effet ?
3. Une ligne a pour notes $G = 4$, $F = 1$ et $D = 1$. Faut-il une action ? Répondez par oui ou non et justifiez.
4. On ajoute un capteur qui arrête la machine avant l'effet. Quelle note change ?
5. Une machine marche 95 h en moyenne entre deux pannes, et il faut 5 h pour la réparer. Que vaut sa disponibilité ?

**Solution**

1. **Perte, dégradation, fonction intempestive.** À revoir : [Règle 1](#regle-1-poser-trois-questions-a-chaque-fonction).
2. **Une cause.** Le mode est « vide insuffisant ». À revoir : [Règle 2](#regle-2-ecrire-la-ligne-de-la-cause-a-l-effet).
3. **Oui.** Une gravité de 4 demande toujours une action. À revoir : [Règle 4](#regle-4-agir-puis-recalculer).
4. **$D$.** La gravité ne change pas. À revoir : [Règle 4](#regle-4-agir-puis-recalculer).
5. **95 %.** $95/(95 + 5)$. À revoir : [Règle 5](#regle-5-relier-les-pannes-au-temps).

## L'essentiel

- On part des fonctions, pas des pannes connues. Trois questions : plus, mal, ou au mauvais moment ?
- Une ligne se lit : cette cause produit ce mode, qui a cet effet, et on le voit comme ceci.
- On agit si la criticité atteint 12, ou si une personne est exposée :
  - $\boldsymbol{C = G \times F \times D}$
- Un contrôle change $D$, l'entretien change $F$, la conception change $G$.
- Pannes et réparations :
  - $\boldsymbol{\text{MTBF} = \dfrac{1}{\lambda}}$ et $\boldsymbol{R(t) = e^{-\lambda t}}$
  - $\boldsymbol{A = \dfrac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}}$
- Image mentale : un départ en vacances. On ne fait pas la liste des pannes passées. On demande, pour chaque chose utile : et si elle manque, si elle marche mal, si elle se déclenche toute seule ?

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Choisir la bonne AMDEC | produit, procédé ou moyen : quel objet étudie-t-on ? | Trois analyses |
| Trouver les pannes possibles | ne marche plus, marche mal, marche au mauvais moment | Règle 1 |
| Écrire une ligne | cause, mode, effet sur une fonction de service, détection | Règle 2 |
| Noter une ligne | trois notes de 1 à 4, multipliées | Règle 3 |
| Décider d'agir | 12 ou plus, ou gravité 4 | Règle 4 |
| Choisir une action | entretien : fréquence ; contrôle : détection ; conception : gravité | Règle 4 |
| Dépenser un budget | gravité 4 d'abord, puis comparer les combinaisons | Exercice 5 |
| Calculer une chaîne de pièces | additionner les taux, puis prendre l'inverse | Règle 5 |
| Vérifier une disponibilité | temps entre pannes ÷ (temps entre pannes + réparation) | Règle 5 |
| Fixer un délai entre deux essais | $-\ln(1 - p_{\max})/\lambda$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [NF EN IEC 60812, octobre 2018, analyse des modes de défaillance et de leurs effets (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-iec-60812/failure-modes-and-effects-analysis-fmea-and-fmeca/fa190819/82106) : mots de la méthode, classement des modes.
- [Règlement (UE) 2023/1230 sur les machines (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) : obligations du fabricant à partir du 20 janvier 2027.

## Vidéos et liens

- [Vidéos : AMDEC, méthode et criticité (YouTube)](https://www.youtube.com/results?search_query=AMDEC+m%C3%A9thode+criticit%C3%A9+gravit%C3%A9+fr%C3%A9quence+d%C3%A9tection)
- [Vidéos : fiabilité, taux de défaillance et MTBF (YouTube)](https://www.youtube.com/results?search_query=fiabilit%C3%A9+taux+de+d%C3%A9faillance+MTBF)
