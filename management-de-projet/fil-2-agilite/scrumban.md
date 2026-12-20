---
id: Timmy-MGT-AGI-SCRU-002
titre: Scrumban : le tempo du sprint, le flux du Kanban
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [informatique, scrumban, hybride]
ordre: 4
resume: L'hybride qui garde la cadence et les événements de Scrum et les limites de flux du Kanban : engagement de sprint allégé, buffer d'urgence, WIP limité et loi de Little. Pour les équipes qui ont un produit en production et des interruptions qui arrivent en continu.
---

> **Fil rouge 2 (agilité)** · **Référentiel : Guide Scrum (novembre 2020) et The Kanban Guide v2025.5 ; Scrumban (Corey Ladas, 2009)** · **Vient de** : [Scrum](scrum.md) · [Kanban](kanban.md) · **Sert à** : [SAFe](safe.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (gestion des flux, conduite de projet) ; référentiels du métier : Guide Scrum (novembre 2020) et The Kanban Guide v2025.5 (kanbanguides.org)

**À la fin de ce cours, vous saurez :**

- ranger une demande : réserve d'urgence ou travail prévu (exercice 1) ;
- calculer une limite de tâches en cours (exercice 2) ;
- choisir entre Scrum, Kanban et Scrumban avec des mesures (exercice 3) ;
- dimensionner une réserve d'urgence (exercices 4 et 6) ;
- recharger la liste à temps et arbitrer une urgence (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème que ni Scrum ni Kanban ne résout seul

L'équipe Orion, 8 personnes, maintient un logiciel de gestion des congés, déjà en production chez 40 clients. Deux réalités cohabitent :

- **le rythme** : l'évolution du produit a besoin d'un engagement, d'une démonstration et d'une livraison toutes les deux semaines ;
- **les urgences** : un bug bloquant chez un client, un correctif de sécurité, une donnée à corriger arrivent sans prévenir.

Sur les 6 derniers sprints (sprints 8 à 13), les urgences ont coûté 4, 6, 3, 5, 5 et 7 points, soit 5 points en moyenne par sprint.

Le problème n'est ni le rythme ni le flux pris séparément : c'est leur cohabitation. Un engagement Scrum rempli à 100 % casse à la première urgence ; un flux Kanban pur ne donne aucun point de comparaison d'un mois sur l'autre.

Scrumban, proposé par Corey Ladas en 2009, part d'un constat simple : **garder le tempo de Scrum, mais ne jamais remplir le sprint à 100 %**.

::: facile
Une équipe crée de nouvelles fonctions.
Elle reçoit aussi des urgences.
Scrum aime le travail prévu.
Kanban aime le flux continu.
Il faut les 2 ensemble.
:::

## L'engagement du sprint et le buffer d'urgence

Scrumban garde la boîte de temps de Scrum : un sprint de 2 semaines, avec Sprint Planning, Sprint Review et Sprint Retrospective (Guide Scrum, novembre 2020). Les points et la vélocité ne sont pas dans le Guide Scrum : ce sont des pratiques courantes d'estimation, que l'équipe Orion utilise.

L'**engagement** est l'ensemble des points tirés en Sprint Planning pour atteindre l'objectif de Sprint. Il ne couvre qu'une partie de la capacité, ici 80 %.

Le reste forme le **buffer d'urgence** (réserve) : de la capacité laissée libre exprès pour absorber les interruptions sans casser l'engagement (dessin 3).

```mermaid
flowchart TB
    C["Capacité du sprint<br/>34 points"] --> E["Engagement<br/>27 points"]
    C --> B["Buffer d'urgence<br/>7 points"]
    E --> D["User stories planifiées<br/>tirées du Product Backlog"]
    B --> U["Urgences du sprint<br/>support et correctifs"]
    E --> R["Sprint Review et livraison<br/>toutes les 2 semaines"]
    U --> R
    R --> K["Sprint Retrospective<br/>ajuste le buffer"]
```

**Sur le schéma.**

- **Deux réservoirs.** L'engagement (27 points) est prévisible ; le buffer (7 points) est flexible.
- **Une seule revue.** Les deux réservoirs se vident en parallèle puis convergent vers la même Sprint Review.
- **Interprétation.** La Sprint Retrospective sert de vanne : si les urgences débordent du buffer deux sprints de suite, on le passe à 25 % de la capacité.

::: facile
La méthode **Scrumban** garde le sprint de 2 semaines.
L'équipe s'engage sur une partie de son temps.
Elle garde le reste pour les urgences.
Cette réserve s'appelle le **tampon**.
:::

## Quand choisir Scrumban, et quand ne pas le choisir

La méthode n'est ni un Scrum amélioré ni un Kanban à horaires. Elle se justifie par deux conditions réunies :

- l'équipe a besoin d'une **cadence** : livraison, démonstration, engagement ;
- elle subit des **interruptions** qui arrivent chaque semaine.

Avec une seule des deux conditions, on choisit Scrum ou Kanban, pas l'hybride (dessin 2).

![Dessin 2 : matrice de choix ; Scrum pour un produit en construction avec flux régulier et peu d'interruptions, Kanban pour un flux continu de support sans cadence imposée, Scrumban pour un produit en production qui combine livraisons régulières et interruptions hebdomadaires](img/scrumban-matrice.svg)

Le test du terrain se chiffre avec la part $p$ de la capacité prise par les urgences. Les seuils de 10 % et 15 % sont des repères d'équipe, pas une norme.

**Ce que cela représente.**

- **Données.** Urgences moyennes $\bar{u} = 5$ points ; capacité $C = 34$ points.
- **Méthode.** On divise les urgences par la capacité : $p = \dfrac{\bar{u}}{C} = \dfrac{5}{34}$.
- **Résultat.** $p \approx 0{,}147$, soit environ 15 %.
- **Interprétation.** Sous 10 %, Scrum pur suffit : on ajoute les demandes au Product Backlog. Vers 15 %, l'engagement casse presque à chaque sprint : Orion est dans la zone où Scrumban s'impose.

> **À retenir** : Scrumban ne mélange pas tout et n'importe quoi. Il sépare la capacité en deux réservoirs aux règles distinctes : un engagement prévisible et un buffer qui absorbe le flux imprévisible.

::: facile
Scrumban sert quand on a 2 besoins.
L'équipe a besoin d'un rythme régulier.
Elle reçoit aussi beaucoup d'urgences.
Avec peu d'urgences, Scrum suffit.
:::

## Le board hybride : colonnes de flux et file d'urgences

Le board (tableau) combine le Kanban et le sprint. Les colonnes « En cours » et « En revue » ont des limites de WIP, comme en Kanban (dessin 1).

Une colonne **Urgences**, à gauche, reçoit les interruptions avec sa propre limite de 3 cartes. Une carte qui y entre ne passe pas par le Product Backlog : elle tire son travail du buffer, pas de l'engagement.

![Dessin 1 : board Scrumban du sprint 14 au jour 5 ; file Urgences avec 2 cartes sur 3, À faire avec les user stories de l'engagement, En cours limitée à 6 cartes, En revue limitée à 3, Terminé avec 15 cartes sorties ; débit 3 cartes par jour, WIP au plus 9, temps de cycle moyen 3 jours](img/scrumban-board.svg)

Le **WIP** (travail en cours) compte les cartes commencées et pas encore terminées, comme le définit The Kanban Guide : ici, les colonnes « En cours » et « En revue ». Les cartes de « Urgences » et de « À faire » attendent : elles ne sont pas encore commencées.

**Ce que cela représente.**

- **Données.** Limites : 6 cartes « En cours », 3 cartes « En revue » ; débit mesuré $D = 3$ cartes par jour.
- **Méthode.** La limite totale est $\text{WIP} = 6 + 3 = 9$ cartes ; la loi de Little (cours [Kanban](kanban.md)) donne $T = \dfrac{\text{WIP}}{D} = \dfrac{9}{3}$.
- **Résultat.** $T = 3$ jours de temps de cycle moyen.
- **Interprétation.** Les stories sont découpées en cartes d'environ un point : 3 cartes par jour pendant 10 jours font 30 cartes, pour les 33 points livrés du sprint.

::: facile
Le tableau a des colonnes, comme Kanban.
Chaque colonne a un nombre maximum de tâches.
Une colonne à gauche reçoit les **urgences**.
On divise le nombre de tâches en cours par le débit.
On obtient le temps moyen d'une tâche.
:::

# Les règles et les indicateurs

## L'engagement du sprint : ne jamais remplir à 100 %

La règle centrale de Scrumban tient en deux formules. La capacité $C$ du sprint, en points, est la vélocité moyenne des sprints passés ; l'engagement n'en prend qu'une fraction.

$$\text{Engagement} = 0{,}8 \times C$$

Le buffer prend le reste de la capacité :

$$\text{Buffer} = 0{,}2 \times C$$

**Ce que cela représente.**

- **Données.** Vélocité moyenne d'Orion : $C = 34$ points.
- **Méthode.** $0{,}8 \times 34 = 27{,}2$ et $0{,}2 \times 34 = 6{,}8$, arrondis au point entier.
- **Résultat.** Engagement de 27 points, buffer de 7 points, et $27 + 7 = 34 = C$.
- **Interprétation.** Rien n'est gaspillé : 7 points sont réservés d'avance aux urgences. Le buffer coûte 20 % des points de stories, et il rapporte un engagement tenu dans environ 92 % des sprints (exemple travaillé).

![Dessin 3 : barre de capacité du sprint 14, 34 points au total, 27 points d'engagement en bleu réservés aux user stories, 7 points de buffer d'urgence en orange laissés libres pour absorber les interruptions](img/scrumban-capacite.svg)

## Les limites de WIP et la loi de Little

The Kanban Guide (v2025.5) demande de suivre quatre mesures du flux :

- le **WIP** : le nombre de cartes commencées et pas encore terminées ;
- le **débit** $D$ (*Throughput*) : le nombre de cartes terminées par jour ;
- l'**âge des éléments** (*Work Item Age*) : le temps écoulé depuis le début d'une carte encore en cours ;
- le **temps de cycle** $T$ (*Cycle Time*) : le temps entre le début et la fin d'une carte.

Les limites de WIP se comptent en cartes, pas en points. Elles empêchent l'équipe de démarrer dix travaux en parallèle parce que le sprint « a encore de la marge ». La loi de Little relie trois des mesures, en moyenne, pour un flux stable :

$$\text{WIP} = D \times T$$

On divise les deux membres par $D$, non nul, pour prédire le délai à partir des limites :

$$T = \frac{\text{WIP}}{D}$$

**Ce que cela représente.**

- **Données.** Sprint 13 sans limites : WIP moyen 15 cartes ; sprint 14 avec limites : WIP 9 cartes ; débit $D = 3$ cartes par jour dans les deux cas.
- **Méthode.** $T_{13} = \dfrac{15}{3}$ et $T_{14} = \dfrac{9}{3}$.
- **Résultat.** $T_{13} = 5$ jours et $T_{14} = 3$ jours.
- **Interprétation.** À débit constant, le temps de cycle est proportionnel au WIP : doubler le WIP double l'attente de chaque carte, sans rien produire de plus (dessin 4).

![Dessin 4 : loi de Little, temps de cycle en jours en fonction du WIP en cartes, droite T égale WIP divisé par 3, passant par les points mesurés du sprint 13 sans limites (WIP 15, cycle 5 jours, orange) et du sprint 14 avec limites (WIP 9, cycle 3 jours, bleu)](img/scrumban-little.svg)

**Sur le graphe.**

- **Droite.** Elle part de l'origine avec une pente de $\dfrac{1}{3}$ jour par carte.
- **Point orange.** Sprint 13 : $\dfrac{15}{3} = 5$ jours.
- **Point bleu.** Sprint 14 : $\dfrac{9}{3} = 3$ jours.
- **Interprétation.** Les 6 cartes de WIP retirées font gagner 2 jours à chaque carte.

## La politique d'interruption : les classes de service

Une urgence sans règle est une interruption du travail ; une urgence avec une règle est un cas prévu du flux. The Kanban Guide demande des règles explicites ; la méthode Kanban (Kanban University) les organise en quatre **classes de service** :

| Classe | Exemple | Source de capacité | Règle d'entrée |
|---|---|---|---|
| Expédier | Bug bloquant en production | Buffer | Passe devant tout, entre même si « En cours » est pleine |
| Délai fixe | Demande réglementaire datée | Buffer | Passe devant le standard, pas devant « Expédier » |
| Standard | User story du Product Backlog | Engagement | Tirée en Sprint Planning, WIP normal |
| Intangible | Dette technique | Engagement | Prend le buffer restant en fin de sprint, sinon reportée |

La colonne « Urgences » n'accepte que les deux premières classes ; tout le reste va au Product Backlog. Sa limite de 3 cartes empêche l'effondrement : au-delà, on n'accepte plus et on escalade au Product Owner (dessin 1).

## Le remplissage à la demande

En Scrum, le Sprint Backlog se remplit en une fois, en Sprint Planning. Scrumban ajoute un **point de commande** : quand « À faire » descend sous un seuil, le Product Owner y tire les cartes suivantes du Product Backlog, sans attendre le sprint suivant.

Les événements à date fixe restent : Sprint Planning allégé, Sprint Review, Sprint Retrospective, livraison. Seul le remplissage devient un flux, comme le réapprovisionnement d'un rayon de supermarché.

**Ce que cela représente.**

- **Données.** Débit $D = 3$ cartes par jour ; le Product Owner valide une recharge en une demi-journée : délai $L = 0{,}5$ jour.
- **Méthode.** Il faut assez de cartes pour tenir pendant la recharge : $S = D \times L = 3 \times 0{,}5$.
- **Résultat.** $S = 1{,}5$ carte, arrondi au-dessus : seuil de 2 cartes.
- **Interprétation.** On arrondit vers le haut par prudence : avec 1 carte seulement, l'équipe manquerait de travail avant la fin de la recharge.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| $C$ | Capacité du sprint, en points | Vélocité moyenne : 34 points |
| Engagement | Points tirés en Sprint Planning | 27 points sur 34 |
| Buffer | Capacité libre pour les urgences | 7 points sur 34 |
| WIP | Cartes commencées et pas terminées | Limite totale : 9 cartes |
| $D$ | Débit, cartes terminées par jour | 3 cartes par jour |
| $T$ | Temps de cycle moyen d'une carte | 3 jours |
| Âge d'un élément | Temps écoulé depuis le début d'une carte en cours | Carte commencée il y a 2 jours |
| Classe « Expédier » | Interruption prioritaire | Bug bloquant client |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Scrum<br/>cadence et engagement"] --> SB["Scrumban<br/>buffer d'urgence"]
    K["Kanban<br/>WIP et flux"] --> SB
    SB --> SA["SAFe<br/>échelle et PI"]
```

Scrumban prolonge les deux cours précédents :

- de [Scrum](scrum.md), il garde la boîte de temps, la vélocité, la Sprint Review et la Sprint Retrospective : l'équipe reste comparable d'un sprint à l'autre ;
- de [Kanban](kanban.md), il garde les limites de WIP, la loi de Little et les classes de service : le flux reste mesurable au jour le jour.

Son apport propre est la règle qui les joint : le buffer d'urgence fait de l'interruption une ligne prévue du sprint, et non plus un accident.

Scrumban est le dernier maillon à une seule équipe avant le passage à l'échelle. [SAFe](safe.md) (version 6, mars 2023) reprend cette mécanique pour un train d'équipes : le Planning Interval (PI) de 8 à 12 semaines joue le rôle d'un grand sprint.

Dans SAFe, la répartition de la capacité (*capacity allocation*) réserve une part du PI à la maintenance et aux imprévus : c'est un buffer partagé entre plusieurs équipes. Une équipe qui ne sait pas gérer un buffer à 8 personnes ne saura pas en gérer un à 60.

# Exemple travaillé

L'équipe Orion sort de deux trimestres de Scrum pur, avec des engagements cassés à chaque sprint. On compare le sprint 13, dernier sprint en Scrum pur, et le sprint 14, premier sprint en Scrumban. La capacité reste la même : 34 points.

**Étape 1, mesurer le flux d'urgences.** Sur les sprints 8 à 13, les urgences ont coûté 4, 6, 3, 5, 5 et 7 points.

:::: calcul Moyenne des urgences

- [3] La moyenne est la somme des valeurs divisée par leur nombre $n = 6$ :

  $$\bar{u} = \frac{u_1 + u_2 + \cdots + u_6}{6}$$

- [4] On additionne les six valeurs : $4 + 6 + 3 + 5 + 5 + 7 = 30$.

- [2] On remplace :

  $$\bar{u} = \frac{30}{6}$$

- [1] Résultat :

  $$\bar{u} = 5 \text{ points}$$

::::

Le sprint le plus chargé, le sprint 13, a demandé 7 points. Un buffer de 7 points couvre donc le pire cas mesuré, et la moyenne avec une marge de $\dfrac{7 - 5}{5} = 40\ \%$. On retient un buffer de 7 points et un engagement de 27 points, avec $27 + 7 = 34$.

**Étape 2, fixer les limites de WIP.** Le débit mesuré est de 3 cartes par jour. On veut un temps de cycle moyen d'au plus 3 jours ; la loi de Little donne la limite :

$$\text{WIP} \leq D \times T = 3 \times 3 = 9 \text{ cartes}$$

On répartit les 9 cartes : 6 « En cours » et 3 « En revue ». La file « Urgences », en amont, a 3 places. Le seuil de recharge de « À faire » vaut $3 \times 0{,}5 = 1{,}5$, arrondi à 2 cartes.

**Étape 3, planifier le sprint 14.** Le Product Owner et les Developers tirent 27 points de user stories. Les 7 points restants sont étiquetés « buffer » sur le board, et non « disponible pour une petite fonctionnalité » (dessin 3).

**Étape 4, absorber les urgences.** Sur les 10 jours, 6 urgences arrivent, pour 6 points au total. L'une, de classe « Expédier » et de 2 points, entre « En cours » au jour 4.

Le buffer absorbe les 6 points : il reste $7 - 6 = 1$ point de marge. Aucune user story de l'engagement n'est reportée.

**Étape 5, comparer avec le sprint 13.** En Scrum pur, l'engagement était de 34 points. Les urgences ont pris 7 points sur les stories : $34 - 7 = 27$ points de l'engagement livrés, et deux stories de 3 et 4 points reportées.

Le sprint 14 livre ses 27 points d'engagement plus 6 points d'urgences, soit $27 + 6 = 33$ points, sans report (dessin 5).

![Dessin 5 : comparaison des sprints 13 et 14 ; en Scrum pur, engagement de 34 points dont 7 pris par les urgences, 27 points livrés et 7 points reportés ; en Scrumban, engagement de 27 points tenu et 6 points d'urgences absorbés par le buffer de 7, 33 points livrés sans report](img/scrumban-sprints.svg)

**Sur le graphe.**

- **Sprint 13.** Le contour gris du promis monte à 34 points, le bleu livré s'arrête à 27 : $34 - 27 = 7$ points reportés, exactement la hauteur de la barre orange des urgences.
- **Sprint 14.** Le bleu atteint ses 27 points promis ; l'orange, 6 points, reste sous la ligne pointillée du buffer, 7 points.
- **Interprétation.** Les deux sprints livrent presque autant ($27 + 7 = 34$ contre $27 + 6 = 33$) : Scrumban ne livre pas plus, il livre ce qu'il a promis.

**Étape 6, estimer la fiabilité du buffer.** On modélise la charge d'urgences d'un sprint par une loi normale de moyenne 5 points et d'écart type $s$, calculé sur les 6 sprints mesurés.

:::: calcul Écart type des urgences

- [3] L'écart type de l'échantillon se calcule avec $n - 1 = 5$ au dénominateur :

  $$s = \sqrt{\frac{\sum (u_i - \bar{u})^2}{n - 1}}$$

- [4] Les écarts à la moyenne 5 valent $-1$, $1$, $-2$, $0$, $0$ et $2$ ; leurs carrés ont pour somme $1 + 1 + 4 + 0 + 0 + 4 = 10$.

- [2] On remplace :

  $$s = \sqrt{\frac{10}{5}} = \sqrt{2}$$

- [1] Résultat :

  $$s \approx 1{,}41 \text{ point}$$

::::

**Ce que cela représente.**

- **Données.** Charge d'urgences de moyenne 5 points et d'écart type $s \approx 1{,}41$ point ; buffer de 7 points.
- **Méthode.** Le buffer tient si la charge ne dépasse pas 7 points ; on centre et on réduit : $z = \dfrac{7 - 5}{1{,}41} \approx 1{,}41$.
- **Résultat.** La table de la loi normale donne $P(\text{charge} \leq 7) \approx 0{,}92$ : environ 92 % des sprints tiennent leur engagement. Sans buffer, la probabilité de n'avoir aucune urgence est $P \approx 0$.
- **Interprétation.** Le buffer n'est pas une garantie absolue : environ 8 % des sprints déborderont. Si c'est plus fréquent, la Sprint Retrospective le monte à 8 points.

Le programme refait ce calcul avec la loi normale de la bibliothèque standard :

```python run
from statistics import NormalDist, mean, stdev

URGENT_POINTS = [4, 6, 3, 5, 5, 7]  # urgences des sprints 8 à 13, en points
BUFFERS = [0, 7, 8]  # 0 : Scrum pur, sans buffer

average = mean(URGENT_POINTS)
spread = stdev(URGENT_POINTS)
load = NormalDist(average, spread)
print(f"moyenne : {average} points, écart type : {spread:.2f} point".replace(".", ","))
for buffer in BUFFERS:
    held = load.cdf(buffer)
    print(f"buffer de {buffer} points : {held * 100:.0f} % des sprints tiennent l'engagement")
```

# Pièges classiques

> **Piège classique** : garder tous les événements Scrum et toutes les limites Kanban, sans la règle de partage de la capacité.
>
> L'équipe planifie 34 points d'engagement et applique les limites de WIP : les urgences n'ont nulle part où aller. Des stories sont reportées en silence, et Scrumban devient un Scrum déguisé avec des colonnes en plus.
>
> Détection : comparer l'engagement pris en Sprint Planning à $0{,}8 \times C$. S'il atteint 100 % de la capacité, la règle du buffer n'est pas appliquée.

> **Piège n°2** : transformer le buffer en réserve de fonctionnalités. Le Product Owner, sous pression, y place une « petite user story » de 5 points.
>
> Contre-exemple chiffré : il reste $7 - 5 = 2$ points de buffer, alors que les urgences valent 5 points en moyenne. Le buffer amputé est trop petit : la première urgence de 6 points casse l'engagement, exactement comme en Scrum pur.
>
> Détection : des cartes du buffer qui ne sont pas des urgences en fin de sprint.

> **Piège n°3** : fixer les limites de WIP en points au lieu de cartes. Les points mesurent la taille du travail, pas le nombre de travaux menés en parallèle : une limite de « 12 points en cours » autorise 12 petites cartes simultanées.
>
> Chiffre : 15 cartes en cours à 3 cartes par jour donnent $\dfrac{15}{3} = 5$ jours de cycle, contre 3 jours à WIP 9 (loi de Little).
>
> Détection : compter les cartes commencées un jour quelconque. Si le total dépasse le WIP fixé, la limite n'est pas une limite.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Réserve ou travail prévu ?

**Difficulté : 1/5**

Six demandes arrivent chez l'équipe Orion :

- **a.** Un client ne peut plus ouvrir le logiciel.
- **b.** Les utilisateurs aimeraient une page de statistiques.
- **c.** Un formulaire officiel change dans trois semaines ; la loi l'impose.
- **d.** Un vieux module est difficile à relire ; il faudrait le nettoyer.
- **e.** Un commercial veut une nouvelle couleur de bouton, « tout de suite ».
- **f.** Une faille de sécurité est en train d'être exploitée.

Pour chacune, donner la classe de service. Dire ensuite si elle prend sa place dans la réserve d'urgence ou dans l'engagement.

**Solution**

| Demande | Classe | Place prise dans… |
|---|---|---|
| a | Expédier | la réserve |
| b | Standard | l'engagement d'un prochain sprint |
| c | Délai fixe | la réserve |
| d | Intangible | l'engagement, ou ce qui reste de la réserve en fin de sprint |
| e | Standard | l'engagement d'un prochain sprint |
| f | Expédier | la réserve |

**À retenir.** « Tout de suite » n'est pas une classe de service. Pour la demande **e**, on demande ce qui se passe si l'on attend deux semaines : rien. Elle suit le chemin normal.

## Exercice 2 — Régler les limites de WIP avec la loi de Little

**Difficulté : 2/5**

Le board de l'équipe Éclipse montre un débit de 4 cartes par jour. Le WIP est limité à 8 cartes. L'équipe veut un temps de cycle moyen d'au plus 2,5 jours.

1. Calculer le temps de cycle moyen actuel.
2. Calculer le WIP maximal qui tient 2,5 jours.
3. Conclure et proposer la limite à afficher.

**Solution**

1. $T = \dfrac{\text{WIP}}{D} = \dfrac{8}{4} = 2$ jours : la limite actuelle fait mieux que la cible.

2. $\text{WIP} \leq D \times T = 4 \times 2{,}5 = 10$ cartes. Jusqu'à 10 cartes, le temps de cycle moyen reste sous 2,5 jours.

3. On garde 8 cartes, soit 2 jours en moyenne, avec une marge jusqu'à 10 cartes. Remonter la limite « parce qu'on peut » allongerait l'attente de chaque carte sans livrer plus (dessin 7).

::: demonstration

**Données.** Débit $D = 4$ cartes par jour ; WIP actuel 8 cartes ; cible $T_{\text{cible}} = 2{,}5$ jours.

**On cherche.** Le temps de cycle moyen actuel et le WIP maximal qui respecte la cible.

**Raisonnement.** Démonstration directe : on applique la loi de Little dans les deux sens.

**Étape 1, le temps de cycle actuel.** La loi de Little, divisée par $D$ non nul, donne :

$$T = \frac{\text{WIP}}{D} = \frac{8}{4} = 2$$

**Étape 2, le WIP maximal.** On cherche le WIP tel que le temps de cycle reste sous la cible.

:::: calcul WIP maximal pour 2,5 jours

- [3] On écrit la condition sur le temps de cycle : $\dfrac{\text{WIP}}{D} \leq T_{\text{cible}}$.

- [4] On multiplie les deux membres par $D = 4$, positif : le sens de l'inégalité ne change pas.

  $$\text{WIP} \leq D \times T_{\text{cible}}$$

- [4] Application numérique : $4 \times 2{,}5 = 10$.

- [1] Résultat :

  $$\text{WIP} \leq 10 \text{ cartes}$$

::::

**Conclusion.** Le temps de cycle moyen actuel vaut 2 jours ; la cible de 2,5 jours tient jusqu'à 10 cartes, et on garde la limite de 8 cartes.

:::

```python run
THROUGHPUT = 4  # cartes par jour
CURRENT_WIP = 8
TARGET_CYCLE = 2.5  # jours

cycle = CURRENT_WIP / THROUGHPUT
max_wip = THROUGHPUT * TARGET_CYCLE
print(f"temps de cycle actuel : {cycle:.1f} jours".replace(".", ","))
print(f"WIP maximal pour {TARGET_CYCLE} jours : {max_wip:.0f} cartes".replace(".", ","))
```

![Dessin 7 : graphe de l'exercice 2, droite du temps de cycle T égale WIP divisé par 4, point mesuré à WIP 8 et 2 jours, cible de 2,5 jours qui coupe la droite à WIP 10](img/scrumban-ex2-little.svg)

**Sur le graphe.**

- **Droite.** Elle part de l'origine avec une pente de $\dfrac{1}{4}$ jour par carte.
- **Point bleu.** Le fonctionnement actuel : $\dfrac{8}{4} = 2$ jours.
- **Ligne grise.** La cible de 2,5 jours coupe la droite à $4 \times 2{,}5 = 10$ cartes.
- **Interprétation.** Tout point au-dessus de la ligne grise manque la cible de délai.

## Exercice 3 — Quelle méthode pour quelle équipe ?

**Difficulté : 3/5**

Trois équipes mesurent leurs quatre derniers sprints.

| Équipe | Capacité par sprint | Points d'urgence | Livraison à date régulière ? |
|---|---|---|---|
| Atlas, nouveau site | 40 | 2, 3, 1, 2 | oui |
| Boréal, assistance | 30 | 27, 26, 28, 27 | non |
| Cassini, produit en service | 30 | 6, 5, 7, 6 | oui |

1. Calculer la part moyenne des urgences pour chaque équipe.
2. Choisir une méthode pour chacune, et justifier.
3. Le chef de Boréal veut des sprints « comme les autres équipes ». Que lui répondre ?
4. Dans six mois, Cassini n'a plus que 2 points d'urgence par sprint. Que faire ?

**Solution**

1. Atlas : $2/40 = 5$ %. Boréal : $27/30 = 90$ %. Cassini : $6/30 = 20$ %.

2. Atlas prend **Scrum** : une cadence, et presque pas d'urgences. Boréal prend **Kanban** : presque tout arrive sans prévenir. Cassini prend **Scrumban** : il lui faut une cadence, et les urgences reviennent à chaque sprint.

3. Boréal ne peut prévoir que 3 points sur 30. Un objectif de sprint y serait cassé à chaque fois. Ses mesures à elle sont le débit et le temps de cycle.

4. La part tombe à $2/30 \approx 7$ %. L'équipe peut réduire sa réserve, puis revenir à Scrum. La méthode suit les mesures, pas l'habitude.

![Exercice 3 : part des urgences, 5 % pour Atlas, 20 % pour Cassini, 90 % pour Boréal, et la méthode qui en découle](img/scrumban-ex-choix.svg)

**Sur le graphe.**

- **Barres.** La part de chaque sprint mangée par les urgences.
- **Trait pointillé.** Le repère de 10 % choisi dans ce cours.
- **Interprétation.** La mesure ne suffit pas : Cassini et Boréal dépassent toutes deux 10 %. C'est le besoin de livrer à date régulière qui les sépare.

## Exercice 4 — Dimensionner le buffer d'une équipe de 6

**Difficulté : 3/5**

L'équipe Éclipse, 6 développeurs, a une vélocité moyenne de 30 points par sprint de 10 jours ouvrés. Sur ses 5 derniers sprints, les urgences ont coûté 3, 5, 4, 6 et 5 points. Elle passe en Scrumban.

1. Calculer la répartition engagement / buffer à 80 % / 20 %.
2. Vérifier que le buffer couvre le pire cas mesuré.
3. Une urgence de 7 points arrive le jour 2 : l'engagement tient-il ?

**Solution**

1. Engagement : $0{,}8 \times 30 = 24$ points. Buffer : $0{,}2 \times 30 = 6$ points. On vérifie : $24 + 6 = 30 = C$.

2. Le pire cas mesuré vaut 6 points, autant que le buffer : il est couvert tout juste. La moyenne, $\dfrac{23}{5} = 4{,}6$ points, est couverte avec de la marge.

3. Non. L'urgence de 7 points déborde du buffer de $7 - 6 = 1$ point, pris sur l'engagement : $24 - 1 = 23$ points de stories livrés. Une story d'un ou deux points est reportée, et on l'annonce en Sprint Review au lieu de la masquer (dessin 6).

::: demonstration

**Données.** Capacité $C = 30$ points ; urgences mesurées 3, 5, 4, 6 et 5 points ; urgence nouvelle $U = 7$ points.

**On cherche.** L'engagement $E$, le buffer $B$, et ce que l'urgence de 7 points laisse de l'engagement.

**Raisonnement.** Démonstration directe : on applique la règle des 80 % / 20 %, puis on compare l'urgence au buffer.

**Étape 1, le partage de la capacité.** On note $C$ la capacité et $d$ le débordement. La règle de Scrumban donne :

$$E = 0{,}8 \times C \qquad B = 0{,}2 \times C$$

**Étape 2, l'urgence qui déborde.** Une urgence $U$ plus grande que la réserve prend la différence sur l'engagement :

$$d = U - B \qquad E_{\text{livré}} = E - d$$

**Étape 3, les nombres.** On remplace :

$$E = 0{,}8 \times 30 = 24 \qquad B = 0{,}2 \times 30 = 6$$

La plus grande urgence mesurée vaut 6 points : la réserve la couvre tout juste. Celle de 7 points déborde :

$$d = 7 - 6 = 1 \qquad E_{\text{livré}} = 24 - 1 = 23$$

**Conclusion.** Engagement de 24 points et buffer de 6 points ; le buffer couvre le pire cas mesuré. L'urgence de 7 points déborde de 1 point : on livre 23 points d'engagement, et on l'annonce en Sprint Review.

:::

```python run
CAPACITY = 30
COMMITMENT_SHARE = 0.8
PAST_URGENT = [3, 5, 4, 6, 5]
NEW_URGENT = 7

commitment = round(COMMITMENT_SHARE * CAPACITY)
buffer = CAPACITY - commitment
worst = max(PAST_URGENT)
overflow = max(0, NEW_URGENT - buffer)
delivered = commitment - overflow
print(f"engagement : {commitment} points, buffer : {buffer} points")
print(f"pire cas mesuré : {worst} points, couvert : {'oui' if worst <= buffer else 'non'}")
print(f"débordement : {overflow} point, engagement livré : {delivered} points")
```

![Dessin 6 : barres de l'exercice 4, capacité 30 points, engagement 24, buffer 6, et l'urgence de 7 points qui dépasse le buffer de 1 point, pris sur l'engagement](img/scrumban-ex1-capacite.svg)

**Sur le graphe.**

- **Barre orange.** Le buffer s'arrête à 6 points, au niveau de la ligne pointillée.
- **Barre rouge.** L'urgence, 7 points, dépasse la ligne de $7 - 6 = 1$ point.
- **Interprétation.** Ce point est pris sur la barre bleue de 24 points : $24 - 1 = 23$ points de stories livrés.

## Exercice 5 — Recharger la liste à temps

**Difficulté : 4/5**

Une équipe finit 4 cartes par jour. Elle prend son travail dans la colonne « À faire ». Le Product Owner la recharge, mais il n'est pas toujours là.

1. Il répond en une demi-journée. À combien de cartes faut-il le prévenir ?
2. Il ne passe plus que tous les 2,5 jours. Combien de cartes faut-il dans « À faire » juste après son passage ?
3. Par prudence, il dépose 12 cartes d'un coup. Depuis combien de jours la dernière a-t-elle été choisie quand l'équipe la prend ? Pourquoi est-ce gênant ?
4. Proposer une solution qui garde moins de 6 cartes en attente.

**Solution**

1. Le seuil vaut débit × délai : $4 \times 0{,}5 = 2$ cartes.

2. Il faut tenir 2,5 jours : $4 \times 2{,}5 = 10$ cartes.

3. Douze cartes durent $12/4 = 3$ jours. La dernière a été choisie 3 jours plus tôt : les priorités ont pu changer entre-temps.

4. Le Product Owner passe chaque matin, cinq minutes. Il faut alors $4 \times 1 = 4$ cartes, plus une de marge : **5 cartes**. Il peut aussi désigner un remplaçant.

![Exercice 5 : cartes en attente selon le rythme des passages ; tous les 2,5 jours il en faut 10, chaque jour il en faut 4](img/scrumban-ex-recharge.svg)

**Sur le graphe.**

- **Dents orange.** Dix cartes à chaque passage, puis la colonne se vide en 2,5 jours.
- **Dents vertes.** Quatre cartes chaque matin.
- **Interprétation.** Plus on passe souvent, moins il faut de cartes d'avance. C'est le même dessin que pour un stock de pièces dans le cours sur le [lot de Wilson](../../mathematiques/fil-6-graphes-reseaux/gestion-stocks-wilson.md).

## Exercice 6 — Quand 20 % ne suffisent pas

**Difficulté : 4/5**

L'équipe Polaris a une capacité de 36 points. Sur huit sprints, les urgences ont coûté 2, 9, 4, 3, 7, 5, 8 et 2 points.

1. Calculer la moyenne $\bar{u}$ et l'écart type estimé $s$.
2. Quelle réserve donne la règle des 20 % ? Combien des huit sprints aurait-elle couverts ?
3. On modélise les urgences par une loi normale. Quelle réserve $B$ tient dans 90 % des sprints ? On prendra $z = 1{,}28$.
4. Quel engagement reste-t-il ? Comparer avec Orion, qui se contente de 20 %.

**Solution**

1. La somme vaut 40, donc $\bar{u} = 5$ points. Les carrés des écarts ont pour somme 52, d'où $s = \sqrt{52/7} \approx 2{,}7$ points.

2. $0{,}2 \times 36 = 7{,}2$, soit 7 points. Seuls les sprints à 9 et à 8 points débordent : 6 sprints sur 8 auraient tenu, soit 75 %.

3. La réserve est la moyenne plus une marge :

   $$B = \bar{u} + z\,s = 5 + 1{,}28 \times 2{,}73 \approx 8{,}5$$

   On arrondit à **9 points**, un quart de la capacité.

4. L'engagement passe à $36 - 9 = 27$ points. Les deux équipes ont la même moyenne de 5 points. Mais les urgences de Polaris varient deux fois plus, et sa réserve est plus grande.

![Exercice 6 : deux courbes centrées sur 5 points, étroite pour Orion, large pour Polaris ; une réserve de 7 points couvre 92 % des sprints d'Orion et 77 % de ceux de Polaris](img/scrumban-ex-reserve.svg)

**Sur le graphe.**

- **Même centre.** Les deux équipes reçoivent autant d'urgences en moyenne.
- **Trait rouge.** La réserve de 7 points laisse plus de surface à sa droite pour Polaris.
- **Interprétation.** Les 20 % sont un point de départ. On règle ensuite la réserve sur ses propres mesures, et surtout sur leur variation.

## Exercice 7 — Arbitrer une urgence à mi-sprint (exercice pivot : décision)

**Difficulté : 5/5**

Sprint 15 de l'équipe Orion, jour 5 sur 10 (dessin 8). L'état des lieux :

- engagement : 13 points livrés sur 27 ;
- buffer : 5 points pris sur 7, soit 2 points d'urgences livrées et les 3 cartes de la file « Urgences » (3 points) déjà acceptées ;
- file « Urgences » pleine, 3 cartes sur 3 ; WIP à sa limite, 9 cartes ; débit 3 cartes par jour.

Un client majeur signale un bug actif en production, de classe « Expédier », estimé à 4 points. Le commercial demande de « tout mettre dans le sprint maintenant ».

1. Calculer la capacité restante du buffer.
2. Évaluer l'option « tout accepter maintenant ».
3. Proposer la décision conforme aux classes de service et chiffrer son coût.

**Rappel.** [Kanban](kanban.md) : la loi de Little donne le temps de cycle moyen, WIP divisé par débit. Une carte de plus en cours allonge donc le délai de toutes les autres.

![Dessin 8 : situation de l'exercice 7 à mi-sprint ; engagement 13 sur 27, buffer 5 sur 7, file d'urgences pleine à 3 cartes, et la nouvelle urgence de 4 points fractionnée en un correctif minimal de 2 points, qui entre dans le buffer, et une suite de 2 points renvoyée au sprint 16](img/scrumban-ex3-situation.svg)

**Solution**

1. Buffer restant : $7 - 5 = 2$ points. L'engagement a encore $27 - 13 = 14$ points à livrer en 5 jours : il n'a pas de marge.

2. Tout accepter : le buffer ne couvre que 2 des 4 points, donc $4 - 2 = 2$ points sont pris sur l'engagement, qui finit à $27 - 2 = 25$ points. Une story est reportée.

3. On fractionne. Un correctif minimal de 2 points, qui stoppe le bug, entre tout de suite (classe « Expédier »). La suite, 2 points d'analyse et de correction de fond, est classée « Délai fixe » pour le sprint 16 et prendra sur son buffer.

Le coût annoncé en Sprint Review : le buffer est soldé, $7 - 5 - 2 = 0$ ; l'engagement de 27 points est tenu. La carte « Expédier » contourne la file, qui reste à 3 cartes, mais porte le WIP à 10 cartes pendant le correctif.

::: demonstration

**Données.** Buffer $B = 7$ points, dont 5 déjà pris ; engagement $E = 27$ points ; urgence $U = 4$ points ; correctif minimal $m = 2$ points ; WIP 9 cartes ; débit $D = 3$ cartes par jour.

**On cherche.** L'engagement livré et l'état du buffer selon la décision, et l'effet de la carte urgente sur le temps de cycle moyen.

**Raisonnement.** Raisonnement par disjonction de cas : on examine les deux options, tout accepter ou fractionner. Refuser n'est pas une option, car la classe « Expédier » impose de traiter le bug actif.

**Étape 1, les formules.** On note $P$ les points déjà pris sur la réserve et $W$ le nombre de cartes en cours :

$$R = B - P \qquad T = \frac{W + 1}{D}$$

$R$ est la réserve qui reste. $T$ est le temps de cycle moyen avec une carte urgente de plus, par la loi de Little.

**Étape 2, cas « tout accepter ».** Si $U > R$, le débordement est pris sur l'engagement :

$$E_{\text{livré}} = E - (U - R)$$

**Étape 3, cas « fractionner ».** Si $m \leq R$, l'engagement reste entier :

$$E_{\text{livré}} = E$$

**Étape 4, les nombres.** La réserve restante vaut $R = 7 - 5 = 2$ points. Tout accepter donne :

$$E_{\text{livré}} = 27 - (4 - 2) = 25$$

Le correctif de 2 points tient juste : l'engagement reste à 27 points et la réserve tombe à $2 - 2 = 0$. Dans les deux cas :

$$T = \frac{9 + 1}{3} \approx 3{,}3$$

**Conclusion.** Tout accepter réduit l'engagement à 25 points ; fractionner tient les 27 points et solde le buffer à 0. Dans les deux cas, le temps de cycle moyen passe de 3 à environ 3,3 jours pendant le correctif : on fractionne.

:::

```python run
BUFFER = 7
BUFFER_TAKEN = 5
COMMITMENT = 27
URGENT = 4
MINIMAL_FIX = 2
WIP_LIMIT = 9
THROUGHPUT = 3  # cartes par jour

remaining = BUFFER - BUFFER_TAKEN
overflow_all = max(0, URGENT - remaining)
overflow_split = max(0, MINIMAL_FIX - remaining)
print(f"buffer restant : {remaining} points")
print(f"tout accepter : engagement livré {COMMITMENT - overflow_all} points")
print(f"fractionner : engagement livré {COMMITMENT - overflow_split} points, "
      f"buffer final {remaining - MINIMAL_FIX} point")
cycle = (WIP_LIMIT + 1) / THROUGHPUT
print(f"temps de cycle moyen pendant le correctif : {cycle:.1f} jours".replace(".", ","))
```

**Sur le schéma.**

- **À gauche.** Les réservoirs au jour 5 : $\dfrac{13}{27}$ de l'engagement livré, $\dfrac{5}{7}$ du buffer pris, file pleine.
- **À droite.** L'urgence de 4 points est coupée en $2 + 2$ : le correctif entre dans le buffer, la suite part au sprint 16.
- **Interprétation.** Le fractionnement garde $7 - 5 - 2 = 0$ point de buffer et l'engagement entier.

![Dessin 9 : courbes cumulées des points livrés du sprint 15 ; l'engagement atteint 27 points au jour 10, les urgences 7 points dont le correctif de 2 points au jour 7, le total 34 points ; en pointillé, l'option tout accepter, où l'engagement n'atteint que 25 points](img/scrumban-ex3-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** L'engagement passe de 13 points au jour 5 à 27 points au jour 10.
- **Courbe orange.** Les urgences passent de 2 points au jour 5 à 4 points au jour 7 (correctif), puis à 7 points au jour 9 (file vidée).
- **Courbe verte.** Le total atteint $27 + 7 = 34$ points au jour 10 : la capacité du sprint est soldée.
- **Pointillé gris.** Avec « tout accepter », l'engagement s'arrête à $27 - 2 = 25$ points.
- **Interprétation.** Les deux options livrent 34 points ; seul le fractionnement livre les 27 points promis.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. La capacité est de 40 points. Quels sont l'engagement et la réserve avec la règle du cours ?
2. Le Product Owner veut mettre une petite fonction de 4 points dans la réserve. Pourquoi refuser ?
3. Une équipe n'a presque jamais d'urgence. Faut-il prendre Scrumban ?
4. L'équipe finit 5 cartes par jour et veut un délai moyen de 2 jours. Combien de cartes en cours au plus ?
5. Cette question vient du cours Kanban. Une colonne est pleine et vous avez fini votre carte. Que faites-vous ?

**Solution**

1. **32 et 8 points.** C'est 80 % et 20 % de 40. À revoir : [L'engagement du sprint](#l-engagement-du-sprint-ne-jamais-remplir-a-100).
2. **La première urgence casserait l'engagement.** La réserve ne sert qu'aux urgences. À revoir : le piège n°2 dans [Pièges classiques](#pieges-classiques).
3. **Non, Scrum suffit.** Scrumban demande une cadence et des urgences régulières. À revoir : [Quand choisir Scrumban](#quand-choisir-scrumban-et-quand-ne-pas-le-choisir).
4. **10 cartes.** $5 \times 2 = 10$, par la loi de Little. À revoir : [Les limites de WIP](#les-limites-de-wip-et-la-loi-de-little).
5. **J'aide à vider la colonne pleine.** À revoir : [Kanban](kanban.md).

## L'essentiel

- Le sprint n'est jamais rempli à 100 % : une part fixe de la capacité est réservée d'avance aux interruptions.

  - $\boldsymbol{\text{Engagement} = 0{,}8 \times C}$
  - $\boldsymbol{\text{Buffer} = 0{,}2 \times C}$

- Les limites de WIP se comptent en cartes et fixent le délai moyen par la loi de Little.

  - $\boldsymbol{\text{WIP} = D \times T}$

- Le buffer se cale sur les urgences mesurées : il couvre le pire cas récent.

  - $\boldsymbol{\text{Buffer} \geq \max(u_i)}$

- Le seuil de recharge de « À faire » se déduit du débit et du délai de validation.

  - $\boldsymbol{S = D \times L}$

- Image mentale : la place de parking gardée libre devant l'hôpital. Elle semble perdue, jusqu'à l'arrivée de l'ambulance.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Dimensionner l'engagement du sprint | $\text{Engagement} = 0{,}8 \times C$ | Les règles |
| Absorber les urgences sans casser le sprint | Buffer $= 0{,}2 \times C$, calé sur le pire cas mesuré | Les règles |
| Prédire le délai moyen d'une carte | $T = \text{WIP} / D$ | Les règles |
| Choisir la limite de WIP à afficher | $\text{WIP} \leq D \times T_{\text{cible}}$ | Exercice 2 |
| Trier une demande entrante | Classes de service : Expédier, Délai fixe, Standard, Intangible | Les règles |
| Savoir quand recharger « À faire » | Seuil $S = D \times L$, arrondi au-dessus | Les règles |
| Choisir entre Scrum, Kanban et Scrumban | Matrice : cadence nécessaire ? interruptions chaque semaine ? | Ce que la méthode représente |
| Régler la réserve sur ses mesures | Moyenne des urgences + 1,28 × écart type, pour 9 sprints sur 10 | Exercice 6 |
| Arbitrer une urgence à mi-sprint | Fractionner selon la classe, jamais dépasser le buffer sans l'annoncer | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ken Schwaber et Jeff Sutherland, *Le Guide Scrum*, novembre 2020 (PDF, en français)](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-French.pdf) : sprint, événements, objectif de sprint.
- [*The Kanban Guide*, version de mai 2025 (en anglais)](https://kanbanguides.org/the-kanban-guide/) : travail en cours, débit, âge, temps de cycle.
- [Kanban University, *Guide de la méthode Kanban* (en anglais)](https://kanban.university/kanban-guide/) : classes de service.

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
