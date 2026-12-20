---
id: Timmy-MGT-AGI-SCRU-001
titre: Scrum : livrer un incrément toutes les deux semaines
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [informatique, scrum, agilite]
ordre: 2
resume: Le cadre Scrum complet — responsabilités, événements, artefacts — appliqué au développement d'une application web pour un client interne : backlog produit ordonné, Definition of Done, vélocité et burndown chiffrés, et détection du « Scrum de nom seulement » (Water-Scrum-Fall).
---

> **Fil rouge 2 (agilité)** · **Référentiel : Guide Scrum (K. Schwaber et J. Sutherland, novembre 2020)** · **Vient de** : [MVP et PoC](mvp-poc.md) · **Sert à** : [Kanban](kanban.md), [Scrumban](scrumban.md), [SAFe](safe.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (conduite de projet) ; référentiel du métier : Guide Scrum (K. Schwaber et J. Sutherland, novembre 2020)

**À la fin de ce cours, vous saurez :**

- dire qui décide de quoi dans une équipe Scrum (exercice 1) ;
- prévoir la fin d'un projet avec la vélocité (exercices 2 et 6) ;
- compter seulement le travail fini (exercice 3) ;
- ordonner un backlog et réagir à un retard en cours de sprint (exercices 4 et 5) ;
- reconnaître un faux Scrum et le corriger (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème que Scrum résout

Une équipe développe une application web de gestion des congés pour un client interne, la DRH (direction des ressources humaines).

En prédictif, le cahier des charges est signé, l'équipe travaille six mois, et la DRH découvre le résultat à la fin. Les besoins ont changé en route, personne n'a pu le dire, et la moitié des écrans sont faux.

L'échec n'est pas technique, il est organisationnel : **le retour d'expérience arrive trop tard pour servir**.

Le fil 2 a montré, avec le [produit minimum viable (MVP) et la preuve de concept (PoC)](mvp-poc.md), qu'on peut prouver la valeur sur un petit périmètre avant d'investir. Scrum transforme cette idée en rythme permanent :

- on livre un **incrément** utilisable toutes les deux semaines ;
- le client revoit l'ordre des priorités à chaque cycle ;
- le plan n'est plus un contrat, mais une hypothèse que chaque sprint vient tester.

Le Guide Scrum (K. Schwaber et J. Sutherland, version de novembre 2020, toujours la version officielle) définit Scrum comme un **cadre de travail léger** : trois responsabilités, cinq événements, trois artefacts. Tout le reste (story points, vélocité, burndown) est une pratique complémentaire, que l'équipe choisit.

::: facile
Dans un projet classique, le client voit le résultat à la fin.
Parfois, le résultat lui plaît peu.
La méthode **Scrum** montre un résultat toutes les 2 semaines.
Le client peut changer d'avis à temps.
:::

## Le sprint : une boîte de temps de deux semaines

Le **sprint** est une période de durée **fixe**, d'un mois au plus selon le Guide Scrum. Ici, il dure 2 semaines, soit 10 jours ouvrés.

Au bout du sprint, l'équipe présente un **incrément** : une partie de l'application terminée, testée, démontrable, conforme à la Definition of Done. La cadence ne bouge pas : c'est elle qui rend les mesures comparables d'un sprint à l'autre (dessin 1).

![Dessin 1 : cycle du sprint, backlog produit, Sprint Planning, 10 jours avec Daily Scrum, incrément conforme au DoD, Sprint Review et rétrospective, puis sprint suivant](img/scrum-cycle.svg)

Les événements Scrum s'enchaînent dans cette boîte :

```mermaid
flowchart TB
    BP["Backlog produit<br/>ordonné par la valeur"] --> SP["Sprint Planning<br/>jour 1"]
    SP --> SB["Sprint Backlog<br/>34 points retenus"]
    SB --> DS["Daily Scrum<br/>15 min par jour"]
    DS --> INC["Incrément<br/>conforme au DoD"]
    INC --> RE["Sprint Review<br/>avec la DRH"]
    RE --> RT["Sprint Retrospective<br/>1 amélioration actée"]
    RT --> BP
```

Chaque événement a une question et une durée maximale (*timebox*) :

- le **Sprint Planning** décide **pourquoi** le sprint a de la valeur, **quoi** livrer et **comment** le faire ;
- le **Daily Scrum** (15 min) permet aux Developers de vérifier leur avance vers l'objectif du sprint ;
- la **Sprint Review** montre le résultat aux parties prenantes, ici la DRH ;
- la **Sprint Retrospective** améliore la façon de travailler.

Le Guide Scrum donne les durées maximales pour un sprint d'un mois : 8 h de Planning, 4 h de Review, 3 h de rétrospective. Pour un sprint plus court, ces événements sont « généralement plus courts » ; l'usage les réduit en proportion.

**Ce que cela représente.**

- **Données.** Sprint d'un mois, soit environ 4 semaines : Planning 8 h, Review 4 h, Retrospective 3 h. Notre sprint dure 2 semaines.
- **Méthode.** On applique le rapport des durées, $k = \dfrac{2}{4} = 0{,}5$, à chaque durée maximale, par exemple $8 \times 0{,}5 = 4$ h.
- **Résultat.** Planning $\leq 4$ h, Review $\leq 4 \times 0{,}5 = 2$ h, Retrospective $\leq 3 \times 0{,}5 = 1{,}5$ h.
- **Interprétation.** Ce sont des plafonds, pas des objectifs. Supprimer un événement, c'est supprimer une boucle d'apprentissage.

::: facile
Un **sprint** dure 2 semaines.
À la fin, l'équipe montre un morceau qui marche : l'**incrément**.
Au début, l'équipe choisit le travail.
Chaque jour, elle fait un point de 15 minutes.
À la fin, elle montre le résultat et cherche à s'améliorer.
:::

## L'incrément est la seule mesure qui compte

Un point de situation prédictif peut annoncer « 70 % fait ». En Scrum, il n'y a pas de pourcentage : un élément du backlog est **Terminé** au sens de la Definition of Done, ou il ne compte pas.

Cette règle rend la vélocité, le burndown et les prévisions honnêtes. Elle distingue aussi un incrément d'une démonstration : un code non testé, non relu, non déployé n'est pas un progrès, c'est une dette.

> **À retenir** : Scrum rend le retour d'expérience plus fréquent. Toutes les deux semaines, un incrément Terminé est discuté avec le client, et le plan en tient compte.

::: facile
Une tâche est finie, ou elle reste à faire.
Les tâches finies à moitié comptent pour 0.
Seul le morceau qui marche compte.
:::

# Les règles et les indicateurs

## Trois responsabilités, une seule équipe

Le Guide Scrum 2020 ne parle plus de « rôles » mais de **responsabilités** (*accountabilities*) : Product Owner, Scrum Master et Developers. Ce ne sont pas trois hiérarchies, mais trois responsabilités d'une seule **équipe Scrum**, de 10 personnes au plus (dessin 2).

- **Product Owner.** Une seule personne, pas un comité. Elle ordonne le backlog produit et tranche : sans elle, l'équipe développe « ce qui était prévu » au lieu de « ce qui vaut le plus ».
- **Scrum Master.** Ce n'est pas un chef de projet : il ne distribue pas les tâches. Il fait lever les obstacles et protège le cadre, par exemple en faisant retirer un développeur d'un support qui dévore le sprint.
- **Developers.** Ils s'autogèrent : ils décident comment transformer le backlog en incrément, et ils estiment eux-mêmes le travail. Celui qui fait estime.

![Dessin 2 : trois colonnes, Product Owner qui ordonne le backlog, Scrum Master qui lève les obstacles, Developers qui s'autogèrent ; le client interne s'adresse au Product Owner](img/scrum-roles.svg)

**Sur le schéma.**

- **En haut.** Le client interne, la DRH, n'a qu'une porte d'entrée : le Product Owner.
- **Trois colonnes.** Trois responsabilités côte à côte, sans lien hiérarchique entre elles.
- **Interprétation.** Une seule porte d'entrée empêche les demandes contradictoires (« le DSI veut ceci, la DRH cela ») : il y a toujours un responsable de la valeur.

## Le backlog produit ordonné

Le **backlog produit** (*Product Backlog*) est **une seule liste, ordonnée**. Il n'y a pas de priorités P1, P2, P3 qui se valent : l'ordre est strict. Il sert l'**objectif de produit** (*Product Goal*), le but à long terme de l'équipe.

Le haut de la liste est affiné et estimé ; le bas reste grossier (dessin 3, panneau 1). La règle existe parce que « tout est prioritaire » est le mal le plus courant des projets internes : si deux éléments peuvent être premiers, il n'y a pas de priorité.

![Dessin 3 : backlog produit ordonné, stories affinées et estimées en haut (13, 8, 5, 5 points), épic grossière en bas ; à droite, la porte DoD avec ses cinq cases à cocher avant qu'une story soit Terminée](img/scrum-backlog-dod.svg)

**Sur le schéma.**

- **Panneau 1, en haut.** Quatre stories affinées et estimées, de 13, 8, 5 et 5 points : elles sont prêtes pour un sprint.
- **Panneau 1, en bas.** L'épic « statistiques » reste grossière ; on ne la découpera que si elle remonte.
- **Interprétation.** Le Product Owner gagne un levier d'arbitrage : dire non en bas de liste plutôt que oui à tout.

## La Definition of Done

La **Definition of Done** (DoD) est une liste de contrôle commune à toute l'équipe et valable pour tous les éléments du backlog. Ici, elle compte cinq cases (dessin 3, panneau 2) :

- code relu ;
- tests unitaires couvrant au moins 80 % du code ;
- déploiement en recette ;
- documentation à jour ;
- critères d'acceptation validés par la DRH.

La règle prévient l'échec « c'est fini, sauf les tests » : un projet où 90 % des stories sont « finies à 80 % » n'a rien fini du tout.

La DoD est une **porte**. D'après le Guide Scrum, un élément qui ne la passe pas ne peut ni être livré, ni être présenté en Sprint Review. Il **retourne au backlog produit**, et ses points ne comptent nulle part.

**Sur le schéma.**

- **Panneau 2, la porte.** US2 se présente avec ses 8 points devant cinq cases à cocher.
- **Deux sorties.** Toutes les cases cochées : Terminée. Une case manque : retour au backlog produit.
- **Interprétation.** Si l'équipe se dispute sur « est-ce fini ? », c'est que la DoD est incomplète : on ajoute la case manquante.

## La vélocité

La vélocité n'est pas dans le Guide Scrum : c'est une pratique complémentaire très répandue. Elle mesure la quantité de travail **Terminé** par sprint, en **story points** (une unité relative d'effort, estimée par l'équipe) :

$$V = \sum \text{points des éléments Terminés (conformes à la DoD) dans le sprint}$$

Sur les cinq premiers sprints de l'application congés, l'équipe a livré 30, 33, 34, 36 et 37 points.

**Ce que cela représente.**

- **Données.** $n = 5$ sprints ; vélocités $V_1 = 30$, $V_2 = 33$, $V_3 = 34$, $V_4 = 36$, $V_5 = 37$ points.
- **Méthode.** On divise la somme par le nombre de sprints :

  $$\bar{V} = \frac{30 + 33 + 34 + 36 + 37}{5} = \frac{170}{5}$$

- **Résultat.** $\bar{V} = 34$ points par sprint.
- **Interprétation.** Ce chiffre sert à **prévoir** le sprint 6 et la fin du projet, jamais à juger l'équipe.

![Dessin 4 : histogramme de vélocité sur cinq sprints, 30, 33, 34, 36 et 37 points, avec la ligne de moyenne à 34](img/scrum-velocity.svg)

**Sur le graphe.**

- **Barres.** Chaque barre est un fait passé : des points réellement Terminés, de 30 à 37.
- **Ligne pointillée.** La moyenne $\bar{V} = 34$ sert de repère pour planifier le sprint 6.
- **Interprétation.** La pente montante vient d'une équipe qui apprend ; la moyenne lisse ces écarts.

On contrôle l'ordre de grandeur avec la **capacité** de l'équipe : 5 Developers, 10 jours, 6 h de travail sur le produit par jour.

**Ce que cela représente.**

- **Données.** 5 Developers, 10 jours, 6 h par jour ; vélocité $\bar{V} = 34$ points ; backlog restant de 170 points.
- **Méthode.** Capacité $C = 5 \times 10 \times 6$ h, puis heures par point $h = \dfrac{C}{\bar{V}}$ et nombre de sprints $N = \dfrac{170}{34}$.
- **Résultat.** $C = 300$ h, $h = \dfrac{300}{34} \approx 8{,}8$ h par point, $N = 5$ sprints, soit 10 semaines.
- **Interprétation.** L'ordre de grandeur est cohérent : un point de travail représente environ une journée et demie d'un développeur.

Deux interdits accompagnent ce chiffre :

- on ne compare pas deux équipes : les points sont une unité locale, que chaque équipe estime pour elle-même ;
- on ne fixe pas d'objectif de vélocité : une cible se satisfait en gonflant les estimations, pas en produisant plus (piège n° 2).

## Le burndown de sprint

Le **burndown** (graphique d'avancement) trace, chaque soir du sprint, le **reste à faire** : points du sprint moins points Terminés. Comme la vélocité, c'est une pratique complémentaire : le Guide Scrum laisse l'équipe choisir son outil de suivi.

La **ligne idéale** descend régulièrement de 34 à 0 en 10 jours. Le reste idéal au soir du jour $j$ est une fonction affine de $j$, notée $R(j)$.

:::: calcul Le reste idéal au jour j

- [3] Le pas quotidien est le nombre de points divisé par le nombre de jours : $p = \dfrac{P}{D}$, avec $P = 34$ points et $D = 10$ jours.

- [4] Application numérique du pas : $p = \dfrac{34}{10} = 3{,}4$ points par jour.

- [3] Chaque jour retire $p$ points au reste du soir précédent, en partant de $P$ au jour 0 :

  $$R(j) = P - p \times j$$

- [4] Contrôle aux bornes : $R(0) = 34$ et $R(10) = 34 - 3{,}4 \times 10 = 0$.

- [2] On remplace $P$ et $p$ :

  $$R(j) = 34 - 3{,}4\,j$$

- [4] Exemple au jour 5 : $R(5) = 34 - 3{,}4 \times 5 = 34 - 17 = 17$ points.

- [1] Résultat :

  $$R(j) = 34 - 3{,}4\,j \quad \text{pour } 0 \leq j \leq 10$$

::::

La ligne réelle raconte ce qui se passe vraiment :

- un **plateau** signifie qu'un élément bloque ;
- une **remontée** signifie qu'on a ajouté du périmètre ;
- une **pente raide** signifie qu'un gros élément est passé d'un coup à Terminé.

C'est l'indicateur d'alerte **à l'intérieur** du sprint, là où la vélocité ne parle qu'après coup. Tant que la courbe réelle reste près de l'idéale, le sprint tient. Dès que l'écart dépasse quelques points, le Daily Scrum doit trouver la cause. L'exemple travaillé le trace pour le sprint 6 (dessin 6).

Le tableau fixe le vocabulaire commun à tout le fil.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Story point | Unité relative d'effort estimée par l'équipe (pratique complémentaire) | US4 « workflow » = 13 points, US3 « notification » = 3 |
| Vélocité | Points Terminés (DoD) par sprint (pratique complémentaire) | Moyenne de 34 points sur les sprints 1 à 5 |
| Backlog produit | Liste unique ordonnée, au service de l'objectif de produit | 204 points restants au 1er décembre |
| Sprint Backlog | Objectif du sprint, éléments retenus et plan pour les livrer | 5 stories, 34 points au sprint 6 |
| Incrément | Pas vers l'objectif de produit, conforme à la DoD | Solde, demande, validation : démontrables |
| Definition of Done | Liste de contrôle commune de fin d'élément | Tests ≥ 80 %, recette, doc, critères client |
| Daily Scrum | Point quotidien des Developers, 15 min | « US4 est bloquée : accès LDAP manquant » |
| Sprint Review | Résultat montré aux parties prenantes | La DRH voit l'écran de validation au J10 |
| Sprint Retrospective | Amélioration de la façon de travailler | « Demander les accès avant le sprint » |
| Objectif de sprint | But unique qui donne sa cohérence au sprint | « Poser et valider un congé de bout en bout » |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["MVP et PoC<br/>prouver la valeur en petit"] --> S["Scrum<br/>un incrément<br/>toutes les 2 semaines"]
    S --> K["Kanban<br/>flux continu, sans sprint"]
    S --> SB["Scrumban<br/>cadence Scrum + limites de WIP"]
    S --> SF["SAFe<br/>plusieurs équipes, à l'échelle"]
```

Scrum prolonge le [MVP](mvp-poc.md). Le MVP prouve la valeur une fois, sur un périmètre réduit. Scrum répète la manœuvre toutes les deux semaines, avec un client qui revoit le backlog à chaque Review.

C'est le premier maillon « organisé » du fil 2 : avant Scrum, on apprend à livrer petit ; avec Scrum, on apprend à **livrer petit en équipe, à cadence fixe, avec des mesures**.

Les maillons suivants lèvent les limites de ce chapitre :

- **travail sans fin de sprint naturelle** (support, maintenance) : la boîte de temps devient artificielle, et [Kanban](kanban.md) la remplace par un flux continu limité en WIP ;
- **entre les deux** : [Scrumban](scrumban.md) garde la cadence Scrum et ajoute les limites de WIP de Kanban ;
- **plusieurs équipes sur un même produit** : [SAFe](safe.md) aligne 5 à 12 équipes agiles dans un même train (*Agile Release Train*).

Scrum brille quand les besoins bougent et qu'un client arbitre. Il trébuche quand le travail est un flux continu, quand le périmètre est gelé par contrat (exercice 7), ou quand personne ne peut réellement tenir la responsabilité de Product Owner.

# Exemple travaillé

**Le cas** : l'application web de gestion des congés pour la DRH. Au 1er décembre, le backlog produit compte 204 points restants. La vélocité moyenne de l'équipe (5 Developers, sprints de 2 semaines) vaut 34 points. La mise en production est visée avant les congés d'été.

**Étape 1 — Prévoir avec la vélocité.** On divise le backlog restant par la vélocité moyenne :

$$N = \frac{204}{34} = 6 \text{ sprints}$$

Six sprints de 2 semaines durent $6 \times 2 = 12$ semaines. On vérifie que $6 \times 34 = 204$ points : la fin du développement est estimée fin février, la production en mars.

**Étape 2 — Planifier le sprint 6.** En Sprint Planning, l'équipe fixe l'objectif « poser et valider un congé de bout en bout ». Elle retient cinq stories qui le servent : US2 (8 points), US4 (13), US1 (5), US3 (3) et US6 (5).

Le total vaut $8 + 13 + 5 + 3 + 5 = 34$ points, ni plus ni moins que sa vélocité moyenne (dessin 5). La capacité de 300 h donne $300 / 34 \approx 8{,}8$ h par point, comme sur les sprints précédents.

![Dessin 5 : plan du sprint 6, objectif de sprint, cinq stories pour 34 points (8, 13, 5, 3, 5), capacité de 300 heures](img/scrum-exemple.svg)

**Étape 3 — Suivre le sprint avec le burndown.** Chaque soir, on relève le reste à faire. La ligne idéale suit $R(j) = 34 - 3{,}4\,j$. Les relevés réels du sprint 6 :

| Jour | J0 | J1 | J2 | J3 | J4 | J5 | J6 | J7 | J8 | J9 | J10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Réel (points) | 34 | 34 | 31 | 27 | 27 | 24 | 20 | 16 | 10 | 4 | 0 |
| Idéal (points) | 34 | 30,6 | 27,2 | 23,8 | 20,4 | 17 | 13,6 | 10,2 | 6,8 | 3,4 | 0 |

![Dessin 6 : burndown du sprint 6, courbe réelle de 34 à 0 points contre ligne idéale, écart de 7 points à mi-sprint, annoté avec le rythme requis](img/scrum-burndown.svg)

**Ce que cela représente.**

- **Données.** À J5, reste réel 24 points, reste idéal $R(5) = 17$ points ; il reste $10 - 5 = 5$ jours.
- **Méthode.** Retard $r = 24 - 17$ ; rythme requis $v = \dfrac{24}{5}$, à comparer au pas idéal de 3,4.
- **Résultat.** $r = 7$ points de retard ; $v = 4{,}8$ points par jour, contre $3{,}4$ prévus.
- **Interprétation.** Le rythme requis n'est atteignable que si l'obstacle tombe vite : le Daily Scrum doit trouver la cause aujourd'hui.

Le Daily Scrum identifie la cause : US4 (workflow, 13 points) est bloquée faute d'accès à l'annuaire de l'entreprise (LDAP). Le Scrum Master obtient l'accès en 24 h.

**Sur le graphe.**

- **Courbe bleue.** Plateaux à J1 et J4, puis 4, 6, 6 et 4 points brûlés par jour de J7 à J10.
- **Ligne orange.** La pente idéale de 3,4 points par jour, de 34 à 0.
- **Encadré.** L'écart de 7 points à J5 et le rythme requis de 4,8 points par jour.
- **Interprétation.** Une fois US4 débloquée, la pente devient plus raide que l'idéale, et la courbe touche 0 à J10.

**Étape 4 — Clore et mettre la vélocité à jour.** Les 34 points sont Terminés (DoD complète) et montrés à la DRH en Sprint Review. La rétrospective acte une seule amélioration : « demander les accès (LDAP, serveurs de recette) au lancement du sprint, et non au milieu ».

La vélocité moyenne sur six sprints devient :

$$\bar{V} = \frac{170 + 34}{6} = \frac{204}{6} = 34 \text{ points}$$

Elle est stable : la prévision de l'étape 1 tient toujours.

```python run
import math

VELOCITIES = [30, 33, 34, 36, 37]  # sprints 1 à 5
REMAINING_BACKLOG = 204  # points au 1er décembre
SPRINT_POINTS = 34
SPRINT_DAYS = 10
WEEKS_PER_SPRINT = 2
CHECK_DAY = 5
remaining = [34, 34, 31, 27, 27, 24, 20, 16, 10, 4, 0]  # relevés du sprint 6

mean_velocity = sum(VELOCITIES) / len(VELOCITIES)
sprints_needed = math.ceil(REMAINING_BACKLOG / mean_velocity)
ideal_step = SPRINT_POINTS / SPRINT_DAYS
ideal = [SPRINT_POINTS - ideal_step * day for day in range(SPRINT_DAYS + 1)]
delay = remaining[CHECK_DAY] - ideal[CHECK_DAY]
required_rate = remaining[CHECK_DAY] / (SPRINT_DAYS - CHECK_DAY)
burned = [remaining[day - 1] - remaining[day] for day in range(1, SPRINT_DAYS + 1)]
new_mean = (sum(VELOCITIES) + SPRINT_POINTS) / (len(VELOCITIES) + 1)

print(f"Vélocité moyenne : {mean_velocity:.0f} points")
print(f"Prévision : {sprints_needed} sprints, soit {WEEKS_PER_SPRINT * sprints_needed} semaines")
print(f"Pas idéal : {ideal_step:.1f} points par jour".replace(".", ","))
print(f"Retard à J5 : {delay:.0f} points")
print(f"Rythme requis après J5 : {required_rate:.1f} points par jour".replace(".", ","))
print(f"Points brûlés de J1 à J10 : {burned}")
print(f"Nouvelle vélocité moyenne : {new_mean:.0f} points")
```

# Pièges classiques

> **Piège classique** : le « Scrum de nom seulement » (Water-Scrum-Fall). L'organisation fait des sprints, mais le cahier des charges est gelé avant. La recette est confiée à une équipe séparée en fin de parcours, et la mise en production a lieu une fois par an.
>
> Contre-exemple : le sprint 1 se termine le 12 avril, l'application n'arrive en production que le 15 décembre, soit 247 jours d'attente. La recette découvre alors 45 points à refaire sur 190 produits : $45 / 190 \approx 24\ \%$ du travail perdu.
>
> Détection : mesurez le délai entre « Terminé » et « en production ». S'il se compte en mois, vous êtes en Water-Scrum-Fall, même si tous les événements Scrum ont lieu (exercice 7).

> **Piège n°2** : la vélocité devenue objectif. Un manager exige « +10 % de vélocité par trimestre », soit une cible de $34 \times 1{,}10 \approx 37{,}4$ points.
>
> Sous la pression, les estimations gonflent : l'US2 « demande de congé », estimée 8 points, passe à 10 sans une ligne de code de plus. La moyenne atteint 38 points sans aucune valeur supplémentaire.
>
> Détection : suivez le nombre d'éléments Terminés **et** leur taille estimée. Si les points montent tandis que le nombre d'éléments livrés stagne, l'échelle gonfle. La vélocité se mesure, elle ne se pilote pas.

> **Piège n°3** : le Product Owner fantôme. Le Product Owner est nommé, mais absent de l'affinage du backlog, des Sprint Plannings et des Reviews ; les questions « est-ce le bon écran ? » attendent sa réponse trois semaines.
>
> Contre-exemple : au sprint 7, la DRH découvre en Review que 10 points sur 34 ne correspondent pas au besoin. Refaits au sprint 8, ils ajoutent 10 points aux 170 restants : $\lceil 180 / 34 \rceil = 6$ sprints au lieu de $170 / 34 = 5$, la fin glisse de 2 semaines.
>
> Détection : si plus de 10 à 15 % des éléments sont refusés en Review (ici $10 / 34 \approx 29\ \%$), le Product Owner n'arbitre pas au fil de l'eau.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Qui décide ?

**Difficulté : 1/5**

Six situations se présentent pendant un sprint de l'application congés :

- **a.** Choisir si l'export des soldes passe avant les statistiques.
- **b.** Dire que la story « notification » vaut 3 points.
- **c.** Obtenir un accès au serveur, bloqué depuis deux jours.
- **d.** Choisir comment organiser le code de l'écran de demande.
- **e.** Annuler le sprint : une nouvelle loi rend son objectif inutile.
- **f.** Ramener à 15 minutes un Daily Scrum qui en dure 40.

Pour chacune, dire qui est responsable : Product Owner, Scrum Master ou Developers.

**Solution**

| Situation | Responsable | Pourquoi |
|---|---|---|
| a | Product Owner | il ordonne le backlog produit |
| b | Developers | ceux qui font le travail l'estiment |
| c | Scrum Master | il fait lever les obstacles |
| d | Developers | ils décident comment travailler |
| e | Product Owner | le Guide Scrum lui réserve l'annulation d'un sprint |
| f | Scrum Master | il veille à la durée des événements |

**À retenir.** Le Product Owner répond à « quoi d'abord ? », les Developers à « comment ? », et le Scrum Master à « qu'est-ce qui nous gêne ? ».

## Exercice 2 — Tenir la date avec la vélocité

**Difficulté : 2/5**

Une équipe refait l'intranet d'un hôpital. Ses quatre derniers sprints ont terminé 28, 24, 32 et 28 points. Il reste 150 points. Un sprint dure 2 semaines, et l'ouverture est prévue dans 10 semaines.

1. Calculer la vélocité moyenne.
2. Combien de sprints faut-il, et combien de semaines ?
3. Combien de points l'équipe peut-elle finir avant l'ouverture ?
4. Que proposer au Product Owner ?

**Solution**

1. $\bar{V} = \dfrac{28 + 24 + 32 + 28}{4} = 28$ points par sprint.

2. $150 / 28 \approx 5{,}4$. Un sprint commencé compte en entier : il en faut **6**, soit 12 semaines.

3. 10 semaines font 5 sprints, donc $5 \times 28 = 140$ points.

4. Il manque 10 points. On les retire en bas du backlog, ou l'on ouvre deux semaines plus tard. C'est au Product Owner de choisir, et il peut le faire dès aujourd'hui.

![Exercice 2 : le reste à faire descend de 28 points par sprint ; à l'ouverture, après 5 sprints, il reste encore 10 points](img/scrum-ex-prevision.svg)

**Sur le graphe.**

- **Barres bleues.** Le reste à faire au début, puis à la fin de chaque sprint.
- **Trait rouge.** La date d'ouverture, après 5 sprints.
- **Interprétation.** Le dépassement est petit, et il se voit 10 semaines à l'avance. Retirer 10 points sur 150 ne change presque rien pour les utilisateurs.

## Exercice 3 — Compter la vélocité sans tricher

**Difficulté : 3/5**

Au sprint 8 de l'application congés, l'équipe a travaillé sur quatre stories :

- A (8 points) : terminée et conforme à la DoD ;
- B (5 points) : terminée et conforme à la DoD ;
- C (13 points) : le code est écrit, mais 12 tests unitaires échouent ;
- D (3 points) : en attente de revue de code.

Les vélocités des sprints 5, 6 et 7 valaient 37, 34 et 33 points. Après le sprint 8, le backlog produit compte réellement 124 points, C et D compris.

1. Quelle est la vélocité honnête du sprint 8 ?
2. Que vaut la moyenne des sprints 5 à 8 avec ce compte, et que vaudrait-elle si l'on comptait aussi C et D ?
3. Chaque compte annonce une fin différente. Quel est l'écart de promesse, en sprints et en semaines ?

**Solution**

1. La DoD est une porte : C échoue sur les tests, D sur la revue de code. Aucune des deux n'est Terminée, la vélocité honnête vaut $8 + 5 = 13$ points.

2. Moyenne honnête : $117 / 4 = 29{,}25$ points. En comptant C et D, le sprint 8 afficherait $13 + 13 + 3 = 29$ points, et la moyenne gonflée $133 / 4 = 33{,}25$ points.

3. Au compte honnête, il reste 124 points, soit $124 / 29{,}25 \approx 4{,}24$, donc 5 sprints. Au compte gonflé, on croit qu'il reste $124 - 16 = 108$ points, soit $108 / 33{,}25 \approx 3{,}25$, donc 4 sprints. L'écart vaut 1 sprint : 2 semaines promises à tort.

On corrige C au sprint 9, où elle remonte en tête du backlog produit, et on ne compte que ce qui passe la porte de la DoD.

::: demonstration

**Données.** Stories du sprint 8 : A = 8 et B = 5 Terminées ; C = 13 et D = 3 non Terminées. Vélocités des sprints 5 à 7 : 37, 34, 33. Backlog réel après le sprint 8 : 124 points.

**On cherche.** La vélocité honnête du sprint 8, les deux moyennes, et le nombre de sprints annoncé par chaque compte.

**Raisonnement.** Raisonnement par disjonction de cas : on traite le cas du compte honnête, puis celui du compte gonflé, et on compare les deux prévisions.

:::: calcul Les deux prévisions

- [3] La vélocité du sprint 8 ne somme que les éléments conformes à la DoD : $V_8 = A + B$.

- [4] Application numérique : $V_8 = 8 + 5 = 13$ points.

- [3] La moyenne honnête des sprints 5 à 8 est la somme divisée par 4 :

  $$\bar{V}_{\text{h}} = \frac{37 + 34 + 33 + 13}{4} = \frac{117}{4} = 29{,}25$$

- [4] Le compte gonflé ajoute C et D au sprint 8 : $V_8' = 13 + 13 + 3 = 29$ points.

- [3] La moyenne gonflée remplace 13 par 29 :

  $$\bar{V}_{\text{g}} = \frac{37 + 34 + 33 + 29}{4} = \frac{133}{4} = 33{,}25$$

- [4] Le compte gonflé retire aussi C et D du backlog : $124 - (13 + 3) = 108$ points restants annoncés.

- [3] Un sprint entamé est un sprint dû : on arrondit à l'entier supérieur, noté $\lceil \cdot \rceil$.

- [2] Compte honnête : $\dfrac{124}{29{,}25} \approx 4{,}24$, donc $N_{\text{h}} = \lceil 4{,}24 \rceil = 5$ sprints.

- [2] Compte gonflé : $\dfrac{108}{33{,}25} \approx 3{,}25$, donc $N_{\text{g}} = \lceil 3{,}25 \rceil = 4$ sprints.

- [4] L'écart vaut $N_{\text{h}} - N_{\text{g}} = 5 - 4 = 1$ sprint, et un sprint dure 2 semaines.

- [1] Résultat :

  $$N_{\text{h}} - N_{\text{g}} = 1 \text{ sprint} = 2 \text{ semaines}$$

::::

**Conclusion.** La vélocité honnête du sprint 8 vaut 13 points. La moyenne honnête, 29,25 points, annonce 5 sprints. La moyenne gonflée, 33,25 points, en annonce 4 : ce sont 2 semaines promises à tort.

:::

```python run
import math

WEEKS_PER_SPRINT = 2
PREVIOUS_VELOCITIES = [37, 34, 33]  # sprints 5 à 7
REAL_BACKLOG = 124  # points restants, C et D compris
stories = {"A": (8, True), "B": (5, True), "C": (13, False), "D": (3, False)}

honest_velocity = sum(points for points, done in stories.values() if done)
inflated_velocity = sum(points for points, _ in stories.values())
honest_mean = (sum(PREVIOUS_VELOCITIES) + honest_velocity) / 4
inflated_mean = (sum(PREVIOUS_VELOCITIES) + inflated_velocity) / 4
inflated_backlog = REAL_BACKLOG - (inflated_velocity - honest_velocity)
honest_sprints = math.ceil(REAL_BACKLOG / honest_mean)
inflated_sprints = math.ceil(inflated_backlog / inflated_mean)
gap = honest_sprints - inflated_sprints

print(f"Vélocité honnête du sprint 8 : {honest_velocity} points")
print(f"Moyenne honnête : {honest_mean:.2f} points".replace(".", ","))
print(f"Moyenne gonflée : {inflated_mean:.2f} points".replace(".", ","))
print(f"Compte honnête : {REAL_BACKLOG} / {honest_mean:.2f} -> {honest_sprints} sprints".replace(".", ","))
print(f"Compte gonflé : {inflated_backlog} / {inflated_mean:.2f} -> {inflated_sprints} sprints".replace(".", ","))
print(f"Écart : {gap} sprint, soit {gap * WEEKS_PER_SPRINT} semaines")
```

![Dessin 7 : vélocité des sprints 5 à 8, barres réelles 37, 34, 33 et 13 contre une barre gonflée de 29 au sprint 8, moyennes 29,25 et 33,25](img/scrum-ex1.svg)

**Sur le graphe.**

- **Barres bleues.** Des faits : 37, 34, 33, puis 13 points au sprint 8, la seule valeur conforme à la DoD.
- **Barre en pointillé orange.** Un chiffre qui n'existe pas, 29 points : il fait passer la moyenne de 29,25 (ligne grise) à 33,25 (ligne orange).
- **Interprétation.** Chaque point de moyenne gagné ainsi achète une promesse de livraison que les sprints suivants ne tiendront pas.

## Exercice 4 — Remplir deux sprints dans le bon ordre

**Difficulté : 3/5**

Le Product Owner donne une **valeur** à chaque story, de 0 à 40. L'équipe donne la taille en points. Elle termine environ 20 points par sprint.

| Story | Valeur | Points | Remarque |
|---|---|---|---|
| A, demande en ligne | 40 | 8 | |
| B, validation par le chef | 30 | 5 | |
| C, rappel par courriel | 24 | 3 | a besoin de F |
| D, planning d'équipe | 39 | 13 | |
| E, export du solde | 10 | 2 | |
| F, carnet d'adresses | 0 | 5 | invisible pour l'utilisateur |

1. Calculer la valeur par point de A, B, C, D et E, puis les classer.
2. Pourquoi ne peut-on pas commencer par C ?
3. Remplir le premier sprint, sans dépasser 20 points.
4. Que fait-on au deuxième sprint ?

**Solution**

1. On divise la valeur par les points : C vaut 8, B vaut 6, A et E valent 5, et D vaut 3.

2. C ne marche pas sans F. Le vrai prix de C est donc $3 + 5 = 8$ points pour une valeur de 24, soit 3 par point. C n'est plus en tête.

3. On prend B, A et E : $5 + 8 + 2 = 15$ points, pour une valeur de 80. Il reste 5 points de place, exactement la taille de F. F ne rapporte rien tout de suite, mais débloque C.

4. On prend C, puis D : $3 + 13 = 16$ points, pour une valeur de $24 + 39 = 63$. Les 4 points de marge absorbent un imprévu.

![Exercice 4 : le premier sprint contient B, A, E et F pour 20 points et une valeur de 80 ; le deuxième contient C et D pour 16 points et une valeur de 63](img/scrum-ex-ordre.svg)

**Sur le schéma.**

- **Case grise F.** Elle n'a pas de valeur propre, et elle passe pourtant avant D.
- **Flèche.** C dépend de F : les deux ne peuvent pas être inversées.
- **Interprétation.** Le calcul « valeur par point » donne un premier ordre. Les dépendances le corrigent, et le Product Owner tranche.

## Exercice 5 — Réagir à un burndown à mi-sprint

**Difficulté : 4/5**

Le sprint 9 dure 10 jours ouvrés et contient 40 points. Les relevés du soir sont : J0 : 40, J1 : 40, J2 : 36, J3 : 33, J4 : 33, J5 : 30, J6 : 26, J7 : 26. Le rythme maximal observé depuis J0 est de 4 points brûlés en un jour.

1. Où devrait en être l'équipe à J7 si elle suivait la ligne idéale ?
2. Quel est l'écart entre le réel et l'idéal à J7, et quel rythme faudrait-il pour finir sans rien changer ?
3. Ce rythme est-il atteignable ? Que proposez-vous, chiffres à l'appui ?

**Solution**

1. La ligne idéale descend de $40 / 10 = 4$ points par jour : à J7, il devrait rester $40 - 4 \times 7 = 12$ points.

2. L'écart vaut $26 - 12 = 14$ points de retard. Finir sans rien changer exige $26 / 3 \approx 8{,}7$ points par jour sur les 3 derniers jours.

3. Le maximum observé est 4 points par jour : 8,7 est hors d'atteinte. La seule action efficace est de retirer du périmètre, en accord avec la Product Owner, sans renoncer à l'objectif du sprint.

On sort la story « statistiques » (13 points, bloquée) et « export » (3 points), soit 16 points. Le reste tombe à $26 - 16 = 10$ points, soit $10 / 3 \approx 3{,}3$ points par jour, sous le maximum observé. La Product Owner est prévenue à J7, pas en Review : les 16 points retournent au backlog produit, où elle les reclasse.

::: demonstration

**Données.** Sprint de $P = 40$ points en $D = 10$ jours ; reste réel à J7 : 26 points ; rythme maximal observé : 4 points par jour ; stories retirables : 13 et 3 points.

**On cherche.** Le reste idéal à J7, le retard, le rythme requis avec et sans découpe.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule le rythme requis sans découpe, puis avec découpe, et on compare chacun au maximum observé.

:::: calcul Reste idéal et rythmes requis

- [3] Le reste idéal est une fonction affine du jour : $R(j) = P - \dfrac{P}{D}\,j$.

- [4] Le pas quotidien vaut $\dfrac{P}{D} = \dfrac{40}{10} = 4$ points par jour.

- [2] Au jour 7 :

  $$R(7) = 40 - 4 \times 7 = 12$$

- [4] Le retard est la différence entre le réel et l'idéal : $26 - 12 = 14$ points.

- [3] Le rythme requis divise le reste par les jours restants, $10 - 7 = 3$ jours.

- [2] Sans découpe :

  $$v = \frac{26}{3} \approx 8{,}7 > 4$$

- [4] On retire $13 + 3 = 16$ points : le reste devient $26 - 16 = 10$ points.

- [2] Avec découpe :

  $$v' = \frac{10}{3} \approx 3{,}3 < 4$$

- [1] Résultat :

  $$v \approx 8{,}7 > 4 > v' \approx 3{,}3$$

::::

**Conclusion.** À J7, l'idéal est à 12 points et le réel à 26 : 14 points de retard. Sans découpe, il faudrait 8,7 points par jour, impossible ; en retirant 16 points, 3,3 points par jour suffisent.

:::

```python run
SPRINT_POINTS = 40
SPRINT_DAYS = 10
CHECK_DAY = 7
REMOVED_STORIES = {"statistiques": 13, "export": 3}
remaining = [40, 40, 36, 33, 33, 30, 26, 26]  # relevés de J0 à J7

ideal_step = SPRINT_POINTS / SPRINT_DAYS
ideal_day7 = SPRINT_POINTS - ideal_step * CHECK_DAY
delay = remaining[CHECK_DAY] - ideal_day7
days_left = SPRINT_DAYS - CHECK_DAY
max_burn = max(remaining[day - 1] - remaining[day] for day in range(1, CHECK_DAY + 1))
required_rate = remaining[CHECK_DAY] / days_left
removed = sum(REMOVED_STORIES.values())
new_remaining = remaining[CHECK_DAY] - removed
new_rate = new_remaining / days_left

print(f"Reste idéal à J7 : {ideal_day7:.0f} points")
print(f"Retard à J7 : {delay:.0f} points")
print(f"Rythme maximal observé : {max_burn} points par jour")
print(f"Rythme requis sans découpe : {required_rate:.1f} points par jour".replace(".", ","))
print(f"Après découpe de {removed} points : reste {new_remaining} points")
print(f"Rythme requis avec découpe : {new_rate:.1f} points par jour".replace(".", ","))
```

![Dessin 8 : burndown du sprint 9, reste réel à 26 points à J7 contre idéal à 12, rythme requis de 8,7 points par jour impossible, scénario avec découpe de 16 points](img/scrum-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle stagne à 26 points à J7, quand l'idéale (orange) passe à 12 : l'écart de 14 points.
- **Trait vert vertical.** La découpe fait **descendre** le reste de 26 à 10 points à J7, sans travail fait.
- **Trait vert pointillé.** Une pente d'environ 3,3 points par jour, qui touche 0 à J10.
- **Interprétation.** La cause première est le plan : 40 points engagés pour une vélocité moyenne de 29,25, soit $40 - 29{,}25 = 10{,}75$ points de trop.

## Exercice 6 — Donner une fourchette, pas une date

**Difficulté : 4/5**

Une équipe a terminé 26, 38, 30, 34, 28 et 36 points en six sprints. Il reste 192 points. À chaque sprint, les utilisateurs demandent en moyenne 4 points de plus.

1. Calculer la vélocité moyenne. Combien de sprints annonce-t-elle, sans compter les nouvelles demandes ?
2. Le reste baisse de $V$ points et monte de $a$ points à chaque sprint. Exprimer le nombre de sprints $N$ en fonction du reste $B$.
3. Recalculer $N$ avec les nouvelles demandes.
4. Calculer $N$ avec la moyenne des trois sprints les plus faibles, puis des trois plus forts.
5. Que dire au client ?

**Solution**

1. $\bar{V} = 192 / 6 = 32$ points. On annonce $192 / 32 = 6$ sprints.

2. Après $n$ sprints, il reste $B + a\,n - V\,n$ points. Le projet est fini quand ce reste est nul :

   $$N = \frac{B}{V - a}$$

3. $N = \dfrac{192}{32 - 4} \approx 6{,}9$, donc **7 sprints**.

4. Les trois plus faibles, 26, 28 et 30, donnent une moyenne de 28 : $N = 192 / 24 = 8$ sprints. Les trois plus forts, 34, 36 et 38, donnent 36 : $N = 192 / 32 = 6$ sprints.

5. « Entre 6 et 8 sprints, 7 le plus probable. » Si la date doit être sûre, on annonce 8 sprints, ou l'on convient qu'une demande ajoutée en retire une autre de même taille.

![Exercice 6 : trois droites partent de 192 points et atteignent zéro après 6, 6,9 et 8 sprints selon la vélocité](img/scrum-ex-fourchette.svg)

**Sur le graphe.**

- **Droite verte, droite rouge.** Les cas favorable et défavorable.
- **Écart sur l'axe.** Deux sprints, soit un mois d'incertitude.
- **Interprétation.** La promesse de départ, 6 sprints, est en réalité le cas le plus favorable. Oublier les demandes nouvelles fait promettre trop tôt.

## Exercice 7 — Détecter et traiter un Water-Scrum-Fall (exercice pivot : décision)

**Difficulté : 5/5**

Un prestataire développe l'application congés pour la DRH « en Scrum ». Faits relevés :

- le cahier des charges de 214 points a été signé et gelé avant le sprint 1 ;
- six sprints de 2 semaines ont livré 190 points Terminés, du 12 avril (fin du sprint 1) au 21 juin (fin du sprint 6) ;
- la recette est confiée à une équipe séparée, de juillet à novembre ;
- la mise en production a lieu le 15 décembre ;
- la Product Owner de la DRH ne voit l'application qu'en recette, et 45 points doivent alors être refaits.

1. Quels éléments de Scrum existent, et lesquels manquent ?
2. Quel est le délai entre « Terminé » (fin du sprint 1) et « en production » ?
3. Quelle fraction du travail produit est perdue en reprise ?
4. **Décision** : quels sont les trois premiers changements à imposer, et dans quel ordre ?

**Rappel.** [Cycle de vie d'un projet](../fil-1-predictif/cycle-de-vie.md) : plus une erreur est découverte tard, plus elle coûte cher à corriger. Servez-vous-en pour la question 3.

**Solution**

1. Existent : des sprints à cadence fixe, une vélocité, sans doute Planning, Daily Scrum et rétrospective. Manquent : un incrément qui atteint la production, une Review avec le client, un backlog réordonné (il est gelé), une DoD qui va jusqu'à la production. C'est du Water-Scrum-Fall : des sprints entre deux cascades.

2. Du 12 avril au 15 décembre, on compte 247 jours, environ 8 mois d'attente entre le travail fait et la valeur livrée.

3. $45 / 190 \approx 0{,}237$ : environ 24 % du travail produit est refait en recette. C'est le prix du retour d'expérience tardif.

4. Les trois changements, du plus urgent au plus structurel :

- **(a) Livrer chaque sprint en production.** Le délai tombe à un sprint au plus, 14 jours, soit $247 / 14 \approx 17{,}6$ fois moins ; la DoD s'étend jusqu'à la production.
- **(b) La DRH à chaque Sprint Review**, avec le pouvoir de reclasser le backlog : le retour d'expérience redevient bimensuel.
- **(c) Dégeler le backlog** : les $214 - 190 = 24$ points restants sont réordonnés par la valeur, et l'on renonce à ce qui ne vaut plus rien.

Les sprints, eux, restent : le rythme était bon, il manquait la boucle de valeur.

::: demonstration

**Données.** Fin du sprint 1 le 12 avril, production le 15 décembre ; 190 points Terminés, dont 45 refaits ; cahier des charges de 214 points ; sprint de 14 jours.

**On cherche.** Le délai « Terminé → production », la part de reprise, le gain de la décision (a) et le reste du backlog.

**Raisonnement.** Démonstration directe : on compte les jours, puis on forme les rapports demandés.

On note $t_1$ la fin du sprint 1, $t_2$ la mise en production et $S$ la durée d'un sprint. Le cahier des charges compte $Q$ points, l'équipe en produit $P$ et en refait $P_r$. Les quatre grandeurs cherchées sont :

$$d = t_2 - t_1 \qquad r = \frac{P_r}{P} \qquad g = \frac{d}{S} \qquad R = Q - P$$

On compte les jours : 18 en avril, puis mai à novembre, puis 15 en décembre.

$$d = 18 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + 15 = 247 \text{ jours}$$

Un mois moyen compte environ 30,4 jours, donc le délai vaut environ 8,1 mois. Les trois autres grandeurs valent :

$$r = \frac{45}{190} \approx 0{,}237 \qquad g = \frac{247}{14} \approx 17{,}6 \qquad R = 214 - 190 = 24$$

**Conclusion.** Le délai « Terminé → production » vaut 247 jours, environ 8 mois ; 24 % du travail est refait ; une production par sprint divise le délai par environ 17,6, et 24 points restent à réordonner.

:::

```python run
from datetime import date

SPRINT_LENGTH_DAYS = 14
DAYS_PER_MONTH = 30.4
SPEC_POINTS = 214
DONE_POINTS = 190
REWORK_POINTS = 45
sprint1_end = date(2026, 4, 12)  # année prise pour l'exemple
production = date(2026, 12, 15)

delay_days = (production - sprint1_end).days
delay_months = delay_days / DAYS_PER_MONTH
rework_share = REWORK_POINTS / DONE_POINTS
reduction = delay_days / SPRINT_LENGTH_DAYS
left_points = SPEC_POINTS - DONE_POINTS

print(f"Délai Terminé -> production : {delay_days} jours, soit {delay_months:.1f} mois".replace(".", ","))
print(f"Part de reprise : {rework_share:.3f}, soit {rework_share * 100:.0f} %".replace(".", ","))
print(f"Délai divisé par : {reduction:.1f}".replace(".", ","))
print(f"Points restants à réordonner : {left_points}")
```

![Dessin 9 : Water-Scrum-Fall, cahier des charges gelé, six sprints, recette séparée, une production par an ; délai de 8 mois contre 0,5 mois visé et les trois décisions](img/scrum-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** Les événements Scrum sont pris entre deux cascades : le gel du cahier des charges en amont, la recette unique en aval.
- **Panneau 2.** La barre orange (8 mois) tombe à la barre verte (0,5 mois, un sprint) avec la décision (a).
- **Interprétation.** Ce raccourcissement rend les erreurs visibles au sprint suivant, et non six mois plus tard : les 24 % de reprise fondent.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Deux directeurs demandent deux fonctions différentes. Qui choisit celle qui passe en premier ?
2. Une story de 8 points est codée, mais ses tests ne sont pas faits. Combien de points compte-t-elle ?
3. Il reste 100 points et la vélocité moyenne est de 30. Combien de sprints faut-il ?
4. Un sprint compte 40 points et 10 jours. Au soir du jour 5, il reste 28 points. Quel est le retard, et quel rythme faut-il tenir ?
5. Cette question vient du cours précédent. Que cherche-t-on à apprendre avec un MVP, et que cherche-t-on avec une PoC ?

**Solution**

1. **Le Product Owner.** Il est seul responsable de l'ordre du backlog. À revoir : [Trois responsabilités, une seule équipe](#trois-responsabilites-une-seule-equipe).
2. **Zéro.** Elle ne passe pas la Definition of Done. À revoir : [La Definition of Done](#la-definition-of-done).
3. **4 sprints.** $100 / 30 \approx 3{,}3$, et un sprint commencé compte en entier. À revoir : l'étape 1 de l'[exemple travaillé](#exemple-travaille).
4. **8 points de retard et 5,6 points par jour.** Il devrait rester 20 points, et $28 / 5 = 5{,}6$. À revoir : [Le burndown de sprint](#le-burndown-de-sprint).
5. **Le MVP dit si les gens s'en servent, la PoC dit si c'est faisable.** À revoir : [MVP et PoC](mvp-poc.md).

## L'essentiel

- L'incrément est la seule mesure : un élément est Terminé (DoD) ou ne compte pas.

  - $\boldsymbol{V = \sum \text{points Terminés (conformes à la DoD) dans le sprint}}$

- La vélocité sert à prévoir, jamais à juger ni à comparer deux équipes.

  - $\boldsymbol{N = \left\lceil \dfrac{\text{backlog restant}}{\bar{V}} \right\rceil}$

- Le burndown alerte à l'intérieur du sprint, avant que la Review ne le constate.

  - $\boldsymbol{R(j) = P - \dfrac{P}{D} \times j}$

- L'écart à mi-sprint est l'information qui compte : agir à J5, pas à J10.

  - $\boldsymbol{\text{retard}(j) = \text{reste réel}(j) - R(j)}$

- Finir exige un rythme atteignable ; sinon, on retire du périmètre et on prévient la Product Owner.

  - $\boldsymbol{v = \dfrac{\text{reste}}{\text{jours restants}} \leq v_{\max}}$

- Un Scrum sans incrément livré ni client en Review est une cascade déguisée.

  - $\boldsymbol{d = t_{\text{production}} - t_{\text{Terminé}} \leq \text{durée d'un sprint}}$

- Image mentale : le cuisinier qui goûte le plat toutes les cinq minutes, au lieu d'attendre le service.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Organiser l'équipe | 3 responsabilités, le client passe par le Product Owner | Trois responsabilités, exercice 1 |
| Trier ce qu'on fait en premier | Valeur divisée par les points, corrigée par les dépendances | Le backlog produit ordonné, exercice 4 |
| Définir « fini » sans discuter | Definition of Done, porte à cases à cocher | La Definition of Done |
| Planifier un sprint réaliste | Pas plus de points que la vélocité moyenne, contrôlée par la capacité en heures | La vélocité |
| Prévoir la fin du projet | nombre de sprints $N = \lceil \text{backlog} / \bar{V} \rceil$ : points restants divisés par la vélocité moyenne, arrondi au sprint supérieur | Exemple travaillé, exercice 2 |
| Annoncer une fin réaliste | $N = B / (V - a)$, avec les sprints faibles puis les forts ; $a$ : points ajoutés par sprint | Exercice 6 |
| Voir si le sprint tient | Burndown : reste réel moins reste idéal, chaque soir | Le burndown de sprint |
| Réagir à un retard | Rythme requis comparé au maximum observé, sinon découpe | Exercice 5 |
| Reprendre un faux Scrum | Délai « Terminé → production », Water-Scrum-Fall | Piège classique, exercice 7 |
| Choisir un autre cadre | Flux continu : [Kanban](kanban.md) ; plusieurs équipes : [SAFe](safe.md) | Le lien dans le fil rouge |

# Ressources et liens

## Sources du cours

- [Ken Schwaber et Jeff Sutherland, *Le Guide Scrum*, novembre 2020 (PDF, en français)](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-French.pdf) : responsabilités, événements, durées maximales, artefacts, Definition of Done. Les story points, la vélocité et le burndown n'y sont pas : ce sont des usages d'équipe.

## Vidéos et liens

- [Le Guide Scrum et ses traductions (scrumguides.org)](https://scrumguides.org/)
- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
