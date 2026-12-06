---
titre: Scrumban : le tempo du sprint, le flux du Kanban
niveau: intermediaire
tags: [informatique, scrumban, hybride]
ordre: 4
resume: L'hybride qui garde la cadence et les cérémonies de Scrum et les limites de flux du Kanban : sprint d'engagement allégé, buffer d'urgence, WIP limité et loi de Little. Pour les équipes qui ont un produit en production et des interruptions qui arrivent en continu.
---

> **Fil rouge 2 (agilité)** · **Référentiel : Core Scrumban (Lacey & Adolph) + Kanban University** · **Vient de** : [Scrum](scrum.md) · [Kanban](kanban.md) · **Sert à** : [SAFe](safe.md)

# Ce que la méthode représente

## Le problème que ni Scrum ni Kanban ne résout seul

Une équipe de 8 personnes maintient un produit SaaS de gestion des congés, déjà en production chez 40 clients. Deux réalités cohabitent. D'un côté, l'évolution du produit a besoin d'un rythme : un engagement, une démonstration, une release toutes les deux semaines. De l'autre, les urgences arrivent sans prévenir : un bug bloquant chez un client, un correctif de sécurité, une donnée à corriger en base. En moyenne, 6 demandes urgentes arrivent par sprint, mesurées sur 6 sprints consécutifs : 4, 6, 3, 7, 5 et 5.

Le problème n'est pas le rythme ni le flux pris séparément : c'est leur cohabitation. Un engagement Scrum rempli à 100 % casse à la première urgence ; un flux Kanban pur ne donne aucun point de comparaison d'un mois sur l'autre. Scrumban part d'un constat simple : **garder le tempo de Scrum, mais ne jamais remplir le sprint à 100 %**.

::: facile
Une équipe crée de nouvelles fonctions.
Elle reçoit aussi des urgences.
Scrum aime le travail prévu.
Kanban aime le flux continu.
Il faut les 2 ensemble.
:::

## Le sprint d'engagement et le buffer d'urgence

Scrumban garde la boîte de temps de Scrum : 2 semaines, une Sprint Planning, une revue, une rétrospective. Mais l'engagement pris en Planning ne couvre qu'une partie de la capacité — ici 80 % — et le reste forme un **buffer d'urgence** : de la capacité délibérément laissée libre pour absorber les interruptions sans casser l'engagement (dessin 3).

```mermaid
flowchart TB
    C["Capacité du sprint<br/>34 points"] --> E["Engagement<br/>27 points"]
    C --> B["Buffer d'urgence<br/>7 points"]
    E --> D["User stories planifiées<br/>tirées du backlog"]
    B --> U["Urgences du sprint<br/>support et correctifs"]
    E --> R["Revue et release<br/>toutes les 2 semaines"]
    U --> R
    R --> K["Rétrospective<br/>ajuste le buffer"]
```

Le schéma montre les deux réservoirs qui se remplissent en parallèle puis convergent vers la même revue : l'engagement est prévisible, le buffer est flexible. La rétrospective sert de vanne de réglage : si les urgences ont débordé du buffer deux sprints de suite, on le passe à 25 % de la capacité.

::: facile
La méthode **Scrumban** garde le sprint de 2 semaines.
L'équipe s'engage sur une partie de son temps.
Elle garde le reste pour les urgences.
Cette réserve s'appelle le **tampon**.
:::

## Quand choisir Scrumban — et quand ne pas le choisir

La méthode n'est ni un Scrum amélioré ni un Kanban à horaires. Elle se justifie par deux conditions cumulées : l'équipe a besoin d'une **cadence** (release, démonstration, engagement) et subit des **interruptions** qui arrivent chaque semaine. Une seule des deux conditions → Scrum ou Kanban, pas l'hybride (dessin 2).

![Matrice de choix : Scrum pour un produit en construction avec flux régulier et peu d'interruptions, Kanban pour un flux continu de support sans cadence imposée, Scrumban pour un produit en production qui combine releases régulières et interruptions hebdomadaires](img/scrumban-matrice.svg)

Le test du terrain est chiffré : si les urgences dépassent en moyenne 10 % de la capacité, Scrum pur suffit — on ajoute les demandes au backlog. Au-delà d'environ 15 %, l'engagement casse presque à chaque sprint — chez Orion, les urgences pèsent $5 / 34 \approx 15\ \%$ de la capacité : c'est précisément la zone de bascule.

> **À retenir** : Scrumban ne mélange pas tout et n'importe quoi ; il sépare la capacité en deux réservoirs aux règles distinctes — un engagement prévisible et un buffer qui absorbe le flux imprévisible.

::: facile
Scrumban sert quand on a 2 besoins.
L'équipe a besoin d'un rythme régulier.
Elle reçoit aussi beaucoup d'urgences.
Avec peu d'urgences, Scrum suffit.
:::

## Le board hybride : colonnes de flux et file d'urgences

Le board combine le Kanban et le sprint. Les colonnes sont les mêmes qu'en Kanban, avec des limites de WIP ; une colonne **Urgences** sur la gauche reçoit les interruptions, avec sa propre limite (dessin 1). Une carte qui entre dans « Urgences » ne passe pas par le backlog produit : c'est la définition même d'une interruption, elle tire son travail du buffer, pas de l'engagement.

![Board Scrumban : colonne Urgences avec 2 cartes actives et limite de 3, colonne À faire avec les user stories de l'engagement, En cours limitée à 6 cartes, En revue limitée à 3, Terminé qui se remplit au fil du sprint ; débit mesuré 3 cartes par jour, temps de cycle 3 jours](img/scrumban-board.svg)

Sur ce board, le débit mesuré du sprint 14 est de 3 cartes par jour et la limite de WIP totale (En cours + En revue + Urgences actives) est de 9 cartes. La loi de Little, vue dans le cours [Kanban](kanban.md), donne le temps de cycle :

$$T = \frac{\text{WIP}}{D} = \frac{9}{3} = 3 \text{ jours}$$

::: facile
Le tableau a des colonnes, comme Kanban.
Chaque colonne a un nombre maximum de tâches.
Une colonne à gauche reçoit les **urgences**.
On divise le nombre de tâches en cours par le débit.
On obtient le temps moyen d'une tâche.
:::

# Les règles et les indicateurs

## Le sprint d'engagement : ne jamais remplir à 100 %

La règle centrale de Scrumban tient en une formule. La capacité du sprint en points est mesurée par la vélocité des sprints passés ; l'engagement n'en prend qu'une fraction.

$$\text{Engagement} = 0{,}8 \times C \qquad \text{Buffer} = 0{,}2 \times C$$

Avec une vélocité moyenne $C = 34$ points : engagement de $0{,}8 \times 34 = 27{,}2$, arrondi à 27 points, et buffer de $0{,}2 \times 34 = 6{,}8$, arrondi à 7 points. La somme 27 + 7 = 34 égale la capacité : rien n'est gaspillé, tout est simplement **réaffecté d'avance** aux urgences.

Ce que cela représente : le buffer n'est pas du temps perdu, c'est de l'assurance. Il a un coût — 20 % des points ne partent pas dans les features — et un rendement : le taux de sprints qui tiennent leur engagement passe de presque zéro à environ 84 %, comme la simulation plus bas le montre (dessin 3).

![Barre de capacité du sprint 14 : 34 points au total, 27 points d'engagement en bleu réservés aux user stories, 7 points de buffer d'urgence en orange laissés libres pour absorber les interruptions](img/scrumban-capacite.svg)

## Les limites de WIP et la loi de Little

Les colonnes « En cours » et « En revue » gardent leurs limites de WIP du Kanban, mesurées en cartes, pas en points. C'est la garde-fou qui empêche l'équipe de démarrer dix travaux en parallèle parce que le sprint « a encore de la marge ». La loi de Little relie les trois grandeurs mesurables du board :

$$\text{WIP} = D \times T$$

où $D$ est le débit (cartes terminées par jour) et $T$ le temps de cycle (jours entre le début et la fin d'une carte). Deux arrangements de la même formule donnent les deux lectures de gestion : $T = \text{WIP} / D$ prédit le délai d'une carte à partir des limites, et $D = \text{WIP} / T$ vérifie que les limites tiennent le rythme.

Ce que cela représente : le temps de cycle est une droite qui part de l'origine — doubler le WIP double le délai d'attente de chaque carte, sans rien produire de plus. Sur le sprint 14, WIP de 9 et débit de 3 cartes/jour donnent 3 jours ; sur le sprint 13 sans limites, WIP moyen de 15 donnait 5 jours (dessin 4).

![Graphe exact de la loi de Little : temps de cycle en jours en fonction du WIP en cartes, droite T égale WIP divisé par 3, passant par les points mesurés du sprint 13 sans limites (WIP 15, cycle 5 jours, orange) et du sprint 14 avec limites (WIP 9, cycle 3 jours, bleu)](img/scrumban-little.svg)

## La politique d'interruption : les classes de service

Une urgence sans règle est une interruption du travail ; une urgence avec une règle est un cas du flux. Scrumban formalise quatre classes de service, chacune avec sa politique d'entrée et sa source de capacité :

| Classe | Exemple | Source de capacité | Politique |
|---|---|---|---|
| Expédier | Bug bloquant en production | Buffer | Passe devant tout, entre même si « En cours » est pleine |
| Délai fixe | Demande réglementaire | Buffer | Passe devant le standard, pas devant « Expédier » |
| Standard | User story du backlog | Engagement | Tirée en Planning, WIP normal |
| Intangible | Dette technique | Engagement | Part du buffer restant en fin de sprint, sinon reportée |

Ce que cela représente : la colonne « Urgences » du board n'accepte que les deux premières classes ; tout le reste est rangé dans le backlog et attend son tour. La limite de la colonne Urgences (3 cartes actives) empêche l'effondrement : au-delà, on arrête d'accepter et on escalade au product owner (dessin 1).

## Le remplissage à la demande : on-demand planning

Scrumban remplace la réserve de sprint de Scrum par un point de commande : quand la colonne « À faire » descend sous un seuil (ici 2 cartes), le product owner y tire les cartes suivantes du backlog, sans attendre le prochain Planning. Les cérémonies à cadence fixe restent — Planning allégé, revue, rétrospective, release — mais le remplissage devient un flux.

Ce que cela représente : c'est le même mécanisme qu'un réapprovisionnement de supermarché. Le seuil se calcule avec la loi de Little : pour tenir le rythme de tirage $D = 3$ cartes/jour avec un délai d'approvisionnement (validation product owner) de 1 jour, il faut commander quand il reste $D \times 1 = 3$ cartes — on arrondit à 2 par prudence, car le product owner répond en général en une demi-journée.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| $C$ | Capacité du sprint, en points | Vélocité moyenne : 34 points |
| Engagement | Points planifiés en Planning | 27 points sur 34 |
| Buffer | Capacité libre pour les urgences | 7 points sur 34 |
| WIP | Cartes en cours simultanées | Limite totale : 9 cartes |
| $D$ | Débit, cartes terminées par jour | 3 cartes par jour |
| $T$ | Temps de cycle d'une carte | 3 jours |
| Classe « Expédier » | Interruption prioritaire | Bug bloquant client |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Scrum<br/>cadence et engagement"] --> SB["Scrumban<br/>buffer d'urgence"]
    K["Kanban<br/>WIP et flux"] --> SB
    SB --> SA["SAFe<br/>échelle et PI"]
```

Scrumban prolonge directement les deux cours précédents. De [Scrum](scrum.md), il garde la boîte de temps, la vélocité, la revue et la rétrospective — tout ce qui rend l'équipe comparable d'un sprint à l'autre. De [Kanban](kanban.md), il garde les limites de WIP, la loi de Little et les classes de service — tout ce qui rend le flux mesurable au jour le jour. L'apport propre de Scrumban est la règle qui les joint : le buffer d'urgence, qui transforme l'interruption d'un accident en une ligne budgétaire du sprint.

Vers la suite du fil, Scrumban est le dernier maillon mono-équipe avant le passage à l'échelle. [SAFe](safe.md) réutilise exactement cette mécanique à la dimension d'un train d'équipes : les PI de 10 semaines sont des super-sprints, et la capacité réservée du PI (la « capacity allocation ») n'est rien d'autre qu'un buffer d'urgence partagé entre plusieurs équipes. Une équipe qui ne sait pas gérer un buffer à 8 personnes ne saura pas en gérer un à 60.

# Exemple travaillé

L'équipe Orion, 8 personnes, sort de deux trimestres de Scrum pur avec des engagements cassés à chaque sprint. On compare le sprint 13, dernier sprint en Scrum pur, et le sprint 14, premier sprint en Scrumban. La capacité reste la même : 34 points.

**Étape 1 — Mesurer le flux d'urgences.** Sur les 6 sprints passés, les urgences reçues valent 4, 6, 3, 7, 5 et 5 points. La moyenne vaut :

$$\bar{u} = \frac{4 + 6 + 3 + 7 + 5 + 5}{6} = \frac{30}{6} = 5 \text{ points}$$

Le sprint le plus chargé a demandé 7 points. Un buffer de 7 points couvre la moyenne avec 40 % de marge et le pire cas historique tout juste. On retient buffer = 7 points, engagement = 27 points. ✓ (7 + 27 = 34 = capacité)

**Étape 2 — Fixer les limites de WIP.** Le débit mesuré est de 3 cartes par jour. On veut un temps de cycle d'au plus 3 jours :

$$\text{WIP} \leq D \times T = 3 \times 3 = 9 \text{ cartes}$$

On répartit : 6 cartes en « En cours », 3 en « En revue », et 3 places dans la file « Urgences » (dont 2 actives en moyenne). Le seuil de réapprovisionnement de « À faire » est $D \times 1 = 3$, arrondi à 2 cartes. ✓

**Étape 3 — Planifier le sprint 14.** Le product owner et l'équipe tirent 27 points de user stories. Aucune place n'est laissée au hasard : les 7 points restants sont explicitement étiquetés « buffer » sur le board, pas « disponible pour une petite feature » (dessin 3).

**Étape 4 — Absorber les urgences.** Sur les 10 jours, 6 urgences arrivent, pour 6 points au total — dont une classe « Expédier » de 2 points qui a interrompu « En cours » au jour 4. Le buffer absorbe les 6 points : il reste 1 point de marge. Aucune user story de l'engagement n'est déclassée. ✓

**Étape 5 — Comparer avec le sprint 13.** En Scrum pur, l'engagement était de 34 points et les urgences du sprint ont consommé 8 points prélevés sur les stories : livré final 26 points, et 3 stories reportées. Le sprint 14 livre 27 points d'engagement + 6 points d'urgence = 33 points, sans report (dessin 5).

![Comparaison des sprints 13 et 14 : en Scrum pur, engagement de 34 points dont 8 consommés par les urgences, 26 points livrés et 3 stories reportées ; en Scrumban, engagement de 27 points tenu et 6 points d'urgences absorbés par le buffer de 7, 33 points livrés sans report](img/scrumban-sprints.svg)

**Sur le graphe.** Chaque sprint montre la barre d'engagement et, à côté, la barre orange des urgences. Sprint 13 : le contour gris du promis monte à 34 points, le bleu livré s'arrête à 26 — l'écart vaut $34 - 26 = 8$ points reportés, et la barre orange des urgences (8 points) montre qu'elles ont pris exactement cette place dans la capacité. Sprint 14 : le bleu atteint ses 27 points promis, l'orange (6 points) reste sous la ligne pointillée du buffer (7 points). Vérification : $27 + 6 = 33$ points livrés dans une capacité de 34. ✓ Le buffer de 7 points est exactement ce qui sépare le sprint reporté du sprint tenu.

Simulation du taux de sprints qui tiennent leur engagement, avec et sans buffer :

```python run
import random
random.seed(42)

capacite, engagement, buffer = 34, 27, 7
urgences_moy = 6        # urgences par sprint (moyenne mesurée sur 6 sprints)
points_par_urgence = 1  # moyenne mesurée : 5 points / 6 urgences, arrondi

def taux_tenu(avec_buffer):
    survit = 0
    for _ in range(2000):
        # nombre d'urgences du sprint : moyenne 6, écart-type 2
        n = max(0, int(random.gauss(urgences_moy, 2)))
        charge = n * points_par_urgence
        if avec_buffer:
            cassure = charge > buffer      # le buffer absorbe jusqu'à 7 points
        else:
            cassure = n > 0                # sans buffer, chaque urgence pioche l'engagement
        survit += 0 if cassure else 1
    return survit / 20.0

print(f"Scrum pur, sans buffer : {taux_tenu(False):.0f} % de sprints tiennent l'engagement")
print(f"Scrumban, buffer de {buffer} points : {taux_tenu(True):.0f} % de sprints tiennent l'engagement")
```

Le programme affiche environ 1 % sans buffer et environ 84 % avec buffer de 7 points. L'écart-type de 2 autour de la moyenne de 6 fait que dépasser 7 points arrive dans environ 16 % des sprints : le buffer de 7 points n'est pas une garantie absolue, c'est un compromis chiffré — la rétrospective le remontera à 8 points si les cassures deviennent fréquentes.

# Pièges classiques

> **Piège classique** : garder toutes les cérémonies Scrum et toutes les limites Kanban sans la règle de séparation des capacités. L'équipe planifie 34 points d'engagement ET applique les WIP : les urgences n'ont nulle part où aller, les stories sont déclassées en catimini, et Scrumban devient un Scrum déguisé avec des colonnes en plus. Détection : comparer le points d'engagement pris en Planning à $0{,}8 \times C$ — si c'est 100 % de la capacité, la règle du buffer n'est pas appliquée.

> **Piège n°2** : transformer le buffer en réserve de features. Le product owner, sous pression, y place une « petite user story » de 5 points ; l'urgence de 6 points du sprint suivant casse alors l'engagement, exactement comme en Scrum pur. Contre-exemple chiffré : buffer 7 points − feature 5 points = 2 points réels, or la moyenne des urgences vaut 5 points — le buffer amputé est structurellement sous-dimensionné. Détection : les cartes du buffer qui ne sont pas des urgences en fin de sprint.

> **Piège n°3** : fixer les limites de WIP en points au lieu de cartes. Les points mesurent la taille du travail, pas le nombre de travaux parallèles ; une limite de « 12 points en cours » autorise 12 mini-tâches simultanées, et le temps de cycle explose. Chiffre : 15 cartes en cours à 3 cartes/jour de débit donnent $15/3 = 5$ jours de cycle, contre 3 jours à WIP 9 (loi de Little). Détection : compter les cartes actives un jour quelconque — si le total dépasse le WIP fixé, la limite n'est pas une limite.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dimensionner le buffer d'une équipe de 6

L'équipe Éclipse, 6 développeurs, a une vélocité moyenne de 30 points par sprint de 10 jours ouvrés. Sur ses 5 derniers sprints, les urgences ont coûté 3, 5, 4, 6 et 5 points. En Scrumban, quel engagement et quel buffer proposez-vous ? Une urgence de 7 points arrive le jour 2 : l'engagement tient-il ?

1. Calculer la répartition engagement / buffer à 80 % / 20 %.
2. Vérifier que le buffer couvre le pire cas historique.
3. Conclure sur l'urgence de 7 points.

**Solution complète.**

1. Engagement : $0{,}8 \times 30 = 24$ points. Buffer : $0{,}2 \times 30 = 6$ points. Somme : $24 + 6 = 30$ = capacité. ✓
2. Pire cas historique : 6 points. Buffer de 6 points : couvert tout juste. ✓
3. L'urgence vaut 7 points, le buffer 6 : elle déborde de $7 - 6 = 1$ point, prélevé sur l'engagement — une user story de 1 à 2 points sera reportée, ce qui doit être annoncé en transparence à la revue, pas masqué (dessin 6).

![Barres de l'exercice 1 : capacité 30 points, engagement 24, buffer 6, et l'urgence de 7 points qui dépasse le buffer de 1 point, prélevé sur l'engagement](img/scrumban-ex1-capacite.svg)

**Sur le graphe.** La barre orange de l'urgence (7 points) dépasse la ligne du buffer (6 points) de exactement 1 point — le dépassement se lit comme l'écart entre le haut de la barre et la ligne pointillée. La vérification par le calcul : $7 > 6$, donc 1 point prélevé sur 24 ; l'engagement final vaut $24 - 1 = 23$ points. ✓

## Exercice 2 — Régler les limites de WIP avec la loi de Little

Le board de l'équipe Éclipse montre un débit de 4 cartes par jour. La colonne « En cours » est limitée à 8 cartes. L'équipe veut garantir un temps de cycle d'au plus 2,5 jours. La limite actuelle suffit-elle ? Quel WIP maximal faut-il annoncer ?

1. Calculer le temps de cycle actuel.
2. Calculer le WIP maximal pour tenir 2,5 jours.
3. Conclure et proposer la limite à afficher.

**Solution complète.**

1. $T = \text{WIP} / D = 8 / 4 = 2{,}0$ jours. La limite actuelle donne même mieux que la cible. ✓
2. $\text{WIP} \leq D \times T = 4 \times 2{,}5 = 10$ cartes. Jusqu'à 10 cartes, la promesse de 2,5 jours tient. ✓
3. On peut annoncer « En cours : 8 cartes, cycle garanti 2 jours ; marge jusqu'à 10 cartes, cycle 2,5 jours ». On garde 8 : remonter la limite « parce qu'on peut » ferait perdre le bénéfice du flux (dessin 7).

![Graphe de l'exercice 2 : droite du temps de cycle T égale WIP divisé par 4, point mesuré à WIP 8 et 2 jours, limite de tolérance à 2,5 jours qui coupe la droite à WIP 10](img/scrumban-ex2-little.svg)

**Sur le graphe.** La droite part de l'origine avec une pente de 1/4 jour par carte. Le point bleu (8 cartes, 2 jours) est le fonctionnement actuel, lu puis recalculé : $8/4 = 2$. La ligne grise horizontale à 2,5 jours coupe la droite à WIP 10 : c'est le recalcul $\text{WIP} = 4 \times 2{,}5 = 10$. ✓ Tout point au-dessus de la ligne grise viole la promesse de délai.

## Exercice 3 — Arbitrer une urgence à mi-sprint (exercice pivot : décision)

Sprint 15 de l'équipe Orion, jour 5 sur 10. État des lieux : engagement consommé 13 points sur 27 ; buffer consommé 5 points sur 7 ; la file « Urgences » contient déjà 3 cartes pour 3 points. Un client majeur signale un bug actif en production : l'estimation donne 4 points. Le commercial demande de « le mettre dans le sprint maintenant ». Que décidez-vous, et comment l'annoncez-vous à la revue ? (dessin 8)

1. Calculer la capacité restante de chaque réservoir.
2. Évaluer l'option « tout accepter maintenant ».
3. Proposer la décision conforme aux classes de service et chiffrer son coût.

**Solution complète.**

1. Buffer restant : $7 - 5 = 2$ points. Engagement restant : $27 - 13 = 14$ points, dont 13 déjà en cours ou terminés — il reste environ 1 à 2 points de slack réel sur les stories non entamées. La file Urgences est à sa limite de 3 cartes. ✓
2. Tout accepter (4 points d'un coup) : le buffer ne peut couvrir que 2 points, donc 2 points seront prélevés sur l'engagement ; la file Urgences dépasse sa limite (4 cartes actives pour 3 places), et le WIP total grimpe au-dessus de 9 cartes — le temps de cycle passe de $9/3 = 3$ jours à $(9+2)/3 \approx 3{,}7$ jours pour toute l'équipe : chaque carte du sprint, urgentes comprises, sort plus tard.
3. Décision conforme : la classe « Expédier » autorise l'entrée de l'urgence, mais fractionnée — un correctif minimal de 2 points (le bug actif) entre aujourd'hui et consomme le reste du buffer ; les 2 points d'approfondissement sont déclassés en « Délai fixe » et planifiés à la revue, dans le buffer du sprint 16. Coût annoncé en revue : l'engagement du sprint 15 reste tenu à 27 points ; le buffer est soldé à $7 - 5 - 2 = 0$ ; la file Urgences respecte sa limite. ✓ Le commercial obtient un correctif client sous 48 h au lieu de 5 jours, sans casser la promesse faite aux autres clients.

![Situation de l'exercice 3 à mi-sprint : board avec engagement 13 sur 27, buffer 5 sur 7, file d'urgences pleine à 3 cartes, et la nouvelle urgence de 4 points ; une flèche courbe étiquetée « fractionner » sépare le correctif minimal de 2 points, qui entre dans le buffer, de la suite de 2 points, renvoyée au sprint 16](img/scrumban-ex3-situation.svg)

**Sur le graphe.** Le dessin montre l'arbitrage comme une séparation de la barre d'urgence de 4 points : la partie basse (2 points) s'insère dans le reste du buffer (2 points disponibles), la partie haute (2 points) part dans le sprint 16. La vérification chiffrée : buffer $2 - 2 = 0$ point restant, engagement intact à 27, WIP total $9 + 1 = 10$ cartes sur une seule journée de dépassement — le calcul $10/3 \approx 3{,}3$ jours de cycle montre que le dépassement reste contenu à un tiers de jour, contre 0,7 jour si les 4 points étaient entrés d'un bloc. ✓

![Courbe cumulée des points livrés du sprint 15 de l'exercice 3 : l'engagement atteint 27 points au jour 10, le correctif minimal de 2 points ajoute sa contribution au jour 7, et la ligne pointillée montre la version non fractionnée qui aurait retardé toute la sortie des cartes de près d'un jour](img/scrumban-ex3-graphe.svg)

**Sur le graphe.** La courbe bleue (engagement) atteint 27 points au jour 10, la courbe orange (urgences) 7 points — 5 avant le jour 5, puis le correctif minimal de 2 points au jour 7. La courbe verte du total livré culmine à $27 + 7 = 34$ points au jour 10 : la capacité du sprint est soldée sans débordement. La ligne pointillée grise simule l'option « tout accepter d'un bloc » : les mêmes 34 points ne sont atteints qu'au jour 11, hors sprint. Le calcul du glissement : 2 points de WIP en plus sur 3 cartes/jour de débit donnent $2/3 \approx 0{,}7$ jour de retard sur chaque carte, et le cumul des attentes pousse la sortie finale au jour 11. ✓

# Ce qu'il faut retenir

- Le sprint n'est jamais rempli à 100 % : une part fixe de la capacité est réservée d'avance aux interruptions.

  - $\boldsymbol{\text{Engagement} = 0{,}8 \times C}$
  - $\boldsymbol{\text{Buffer} = 0{,}2 \times C}$

- Les limites de WIP se comptent en cartes et fixent le délai par la loi de Little.

  - $\boldsymbol{\text{WIP} = D \times T}$

- Une interruption est une classe de service avec sa source de capacité, pas un accident.

  - $\boldsymbol{\text{Expédier et Délai fixe tireront du buffer, Standard et Intangible de l'engagement}}$

- Le seuil de réapprovisionnement de « À faire » se déduit du débit et du délai de validation.

  - $\boldsymbol{\text{Seuil} = D \times \text{délai d'approvisionnement}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Dimensionner l'engagement du sprint | $\text{Engagement} = 0{,}8 \times C$ | Les règles |
| Absorber les urgences sans casser le sprint | Buffer $= 0{,}2 \times C$, calé sur le pire cas mesuré | Les règles |
| Prédire le délai d'une carte | $T = \text{WIP} / D$ | Les règles |
| Choisir la limite de WIP à afficher | $\text{WIP} \leq D \times T_{\text{cible}}$ | Les règles |
| Trier une demande entrante | Classes de service : Expédier, Délai fixe, Standard, Intangible | Les règles |
| Savoir quand recharger « À faire » | Seuil $= D \times$ délai d'approvisionnement | Les règles |
| Choisir entre Scrum, Kanban et Scrumban | Matrice : cadence imposée ? flux continu ? les deux ? | Ce que la méthode représente |
| Arbitrer une urgence à mi-sprint | Fractionner selon la classe, jamais dépasser le buffer sans l'annoncer | Exercice 3 |

# Ressources et liens

- [Core Scrumban (Lacey & Adolph) — présentation](https://www.infoq.com/articles/core-scrumban/)
- [Chercher « scrumban tutorial » sur YouTube](https://www.youtube.com/results?search_query=scrumban+tutorial)
- [Chercher « scrumban vs kanban vs scrum » sur YouTube](https://www.youtube.com/results?search_query=scrumban+vs+kanban+vs+scrum)
- [Chercher « classes of service kanban » sur YouTube](https://www.youtube.com/results?search_query=classes+of+service+kanban)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
